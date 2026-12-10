import { randomUUID } from "node:crypto";
import { readFile, unlink } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { z } from "zod";
import {
  auditSshdConfigText,
  maskPrivateKeys,
  requireConfirmation,
  validateSafeHostOrAlias,
  validateSafePath,
} from "./gate.js";
import { appendHostConfig, listConfiguredHosts, runSshBin } from "./ssh-bridge.js";

export interface SshToolSpec {
  name: string;
  category: "status" | "config" | "keys" | "remote" | "audit";
  summary: string;
  mutates: boolean;
  inputSchema: z.ZodTypeAny;
  handler: (input: Record<string, unknown>) => Promise<unknown>;
}

function buildSshBaseArgs(portFlag: "-p" | "-P", port?: unknown): string[] {
  const args = [
    "-o",
    "BatchMode=yes",
    "-o",
    "ConnectTimeout=10",
    "-o",
    "StrictHostKeyChecking=yes",
  ];
  if (typeof port === "number") args.push(portFlag, String(port));
  return args;
}

export const SSH_TOOLS: SshToolSpec[] = [
  {
    name: "ssh_status",
    category: "status",
    summary: "Verifica binários locais (ssh, scp, sftp, ssh-keygen, cloudflared) e modo read-only.",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => {
      const check = async (bin: string, arg = "-V") => {
        try {
          const res = await runSshBin(bin, [arg]);
          return { installed: true, info: (res.stderr || res.stdout).split(/\r?\n/)[0] };
        } catch {
          return { installed: false };
        }
      };
      return {
        ssh: await check("ssh"),
        scp: await check("scp", "-h").catch(() => ({ installed: true })),
        sftp: await check("sftp", "-h").catch(() => ({ installed: true })),
        sshKeygen: await check("ssh-keygen", "-?").catch(() => ({ installed: true })),
        cloudflared: await check("cloudflared", "--version"),
        readOnlyMode: process.env.SSH_READ_ONLY === "true",
      };
    },
  },
  {
    name: "ssh_list_hosts",
    category: "config",
    summary: "Lista os hosts e aliases configurados em ~/.ssh/config (sem ler chaves privadas).",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => listConfiguredHosts(),
  },
  {
    name: "ssh_add_host_config",
    category: "config",
    summary: "Adiciona um novo bloco Host ao ~/.ssh/config (com suporte a ProxyJump e Cloudflare Tunnel). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      alias: z.string().min(1),
      hostName: z.string().min(1),
      user: z.string().min(1),
      port: z.number().int().min(1).max(65535).optional().default(22),
      identityFile: z.string().optional(),
      proxyJump: z.string().optional(),
      cloudflared: z.boolean().optional().default(false),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireConfirmation("ssh_add_host_config", Boolean(input.confirm));
      return appendHostConfig({
        alias: String(input.alias),
        hostName: String(input.hostName),
        user: String(input.user),
        port: typeof input.port === "number" ? input.port : 22,
        identityFile: typeof input.identityFile === "string" ? input.identityFile : undefined,
        proxyJump: typeof input.proxyJump === "string" ? input.proxyJump : undefined,
        cloudflared: Boolean(input.cloudflared),
      });
    },
  },
  {
    name: "ssh_generate_key",
    category: "keys",
    summary: "Gera um par de chaves Ed25519 (ou RSA 4096) via ssh-keygen sem retornar a chave privada. Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      outputPath: z.string().min(1),
      comment: z.string().min(1),
      algorithm: z.enum(["ed25519", "rsa4096"]).optional().default("ed25519"),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireConfirmation("ssh_generate_key", Boolean(input.confirm));
      const safeOut = validateSafePath(String(input.outputPath));
      const args =
        input.algorithm === "rsa4096"
          ? ["-t", "rsa", "-b", "4096", "-C", String(input.comment), "-f", safeOut, "-N", ""]
          : ["-t", "ed25519", "-C", String(input.comment), "-f", safeOut, "-N", ""];
      await runSshBin("ssh-keygen", args);
      return { generated: true, publicKeyPath: `${safeOut}.pub` };
    },
  },
  {
    name: "ssh_keyscan",
    category: "keys",
    summary: "Consulta fingerprint público do servidor remoto via ssh-keyscan.",
    mutates: false,
    inputSchema: z.object({
      host: z.string().min(1),
      port: z.number().int().min(1).max(65535).optional().default(22),
    }),
    handler: async (input) => {
      const host = validateSafeHostOrAlias(String(input.host));
      const port = typeof input.port === "number" ? input.port : 22;
      return runSshBin("ssh-keyscan", ["-H", "-p", String(port), host]);
    },
  },
  {
    name: "ssh_test_connection",
    category: "remote",
    summary: "Testa conectividade SSH em modo BatchMode com StrictHostKeyChecking=yes rodando 'echo OK'.",
    mutates: false,
    inputSchema: z.object({
      target: z.string().min(1).describe("Alias do ~/.ssh/config ou user@host"),
      port: z.number().int().min(1).max(65535).optional(),
    }),
    handler: async (input) => {
      const target = validateSafeHostOrAlias(String(input.target));
      const args = [...buildSshBaseArgs("-p", input.port), target, "echo", "OK"];
      return runSshBin("ssh", args);
    },
  },
  {
    name: "ssh_exec",
    category: "remote",
    summary: "Executa um comando remoto em um servidor SSH via BatchMode (StrictHostKeyChecking=yes). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      target: z.string().min(1),
      command: z.string().min(1),
      port: z.number().int().min(1).max(65535).optional(),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireConfirmation("ssh_exec", Boolean(input.confirm));
      const target = validateSafeHostOrAlias(String(input.target));
      const args = [...buildSshBaseArgs("-p", input.port), target, String(input.command)];
      return runSshBin("ssh", args);
    },
  },
  {
    name: "ssh_scp_transfer",
    category: "remote",
    summary: "Transfere arquivos via scp em modo BatchMode (StrictHostKeyChecking=yes). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      source: z.string().min(1),
      destination: z.string().min(1),
      port: z.number().int().min(1).max(65535).optional(),
      recursive: z.boolean().optional().default(false),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireConfirmation("ssh_scp_transfer", Boolean(input.confirm));
      const source = validateSafePath(String(input.source));
      const destination = validateSafePath(String(input.destination));
      const args = buildSshBaseArgs("-P", input.port);
      if (input.recursive) args.push("-r");
      args.push("--", source, destination);
      return runSshBin("scp", args);
    },
  },
  {
    name: "ssh_sftp_transfer",
    category: "remote",
    summary: "Lê, lista, envia ou baixa arquivos via SFTP (read/ls/put/get) em BatchMode (StrictHostKeyChecking=yes). Exige confirm: true para read/put/get.",
    mutates: true,
    inputSchema: z.object({
      target: z.string().min(1).describe("Alias do ~/.ssh/config ou user@host"),
      operation: z.enum(["read", "ls", "put", "get"]),
      localPath: z.string().optional(),
      remotePath: z.string().min(1),
      port: z.number().int().min(1).max(65535).optional(),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      if (input.operation !== "ls") {
        requireConfirmation(`ssh_sftp_transfer:${String(input.operation)}`, Boolean(input.confirm));
      }
      const target = validateSafeHostOrAlias(String(input.target));
      const remotePath = validateSafePath(String(input.remotePath));
      const baseArgs = [...buildSshBaseArgs("-P", input.port), "-b", "-", target];

      if (input.operation === "read") {
        const tmpFile = path.join(os.tmpdir(), `ssh-master-sftp-${randomUUID()}.tmp`);
        try {
          await runSshBin("sftp", baseArgs, `get ${remotePath} ${tmpFile}\n`);
          const content = await readFile(tmpFile, "utf8");
          return {
            remotePath,
            truncated: content.length > 65536,
            content: maskPrivateKeys(content.slice(0, 65536)),
          };
        } finally {
          await unlink(tmpFile).catch(() => {});
        }
      }

      if (input.operation === "ls") {
        return runSshBin("sftp", baseArgs, `ls -la ${remotePath}\n`);
      }

      const localPath = validateSafePath(String(input.localPath || ""));
      const batchCmd =
        input.operation === "put" ? `put ${localPath} ${remotePath}` : `get ${remotePath} ${localPath}`;
      return runSshBin("sftp", baseArgs, `${batchCmd}\n`);
    },
  },
  {
    name: "ssh_audit_sshd_config",
    category: "audit",
    summary: "Audita o conteúdo de um sshd_config contra diretivas de hardening (PermitRootLogin, PasswordAuthentication, etc.).",
    mutates: false,
    inputSchema: z.object({ content: z.string().min(1) }),
    handler: async (input) => auditSshdConfigText(String(input.content)),
  },
];

export function searchSshCatalog(query?: string) {
  const q = (query ?? "").toLowerCase().trim();
  return SSH_TOOLS.filter(
    (t) =>
      !q ||
      t.name.toLowerCase().includes(q) ||
      t.category.toLowerCase().includes(q) ||
      t.summary.toLowerCase().includes(q)
  ).map((t) => ({ name: t.name, category: t.category, mutates: t.mutates, summary: t.summary }));
}

export function describeSshTool(name: string) {
  const found = SSH_TOOLS.find((t) => t.name === name);
  if (!found) throw new Error(`Ferramenta '${name}' não encontrada.`);
  return { name: found.name, category: found.category, mutates: found.mutates, summary: found.summary };
}
