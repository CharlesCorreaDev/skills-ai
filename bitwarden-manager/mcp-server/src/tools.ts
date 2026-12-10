import { z } from "zod";
import { generateLocalSecret, runBwJson, runBwsJson, runCli } from "./cli-bridge.js";
import {
  redactSecretItem,
  redactVaultItem,
  requireWriteConfirmation,
} from "./gate.js";

export interface ToolSpec {
  name: string;
  category: "status" | "vault" | "secrets-manager" | "generator";
  summary: string;
  mutates: boolean;
  inputSchema: z.ZodTypeAny;
  handler: (input: Record<string, unknown>) => Promise<unknown>;
}

export const BITWARDEN_TOOLS: ToolSpec[] = [
  {
    name: "bw_status",
    category: "status",
    summary: "Verifica disponibilidade de bw/bws e presença de tokens de sessão sem expor segredos.",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => {
      let bwStatus: unknown = { installed: false };
      try {
        bwStatus = await runBwJson(["status"]);
      } catch (e) {
        bwStatus = { installed: false, error: (e as Error).message };
      }
      let bwsInstalled = false;
      try {
        await runCli("bws", ["--version"]);
        bwsInstalled = true;
      } catch {
        bwsInstalled = false;
      }
      return {
        bw: bwStatus,
        bws: { installed: bwsInstalled, tokenConfigured: Boolean(process.env.BWS_ACCESS_TOKEN) },
        readOnlyMode: process.env.BITWARDEN_READ_ONLY === "true",
      };
    },
  },
  {
    name: "vault_list_items",
    category: "vault",
    summary: "Lista itens do cofre Bitwarden (bw list items) com senhas e notas redigidas por padrão.",
    mutates: false,
    inputSchema: z.object({
      search: z.string().optional().describe("Termo de busca opcional"),
      folderId: z.string().optional().describe("Filtrar por ID de pasta"),
      syncFirst: z.boolean().optional().default(false).describe("Executar bw sync antes de listar"),
    }),
    handler: async (input) => {
      if (input.syncFirst) await runCli("bw", ["sync"]);
      const args = ["list", "items"];
      if (typeof input.search === "string" && input.search.trim()) {
        args.push("--search", input.search.trim());
      }
      if (typeof input.folderId === "string" && input.folderId.trim()) {
        args.push("--folderid", input.folderId.trim());
      }
      const items = await runBwJson<Record<string, unknown>[]>(args);
      return items.map((item) => redactVaultItem(item, false));
    },
  },
  {
    name: "vault_get_item",
    category: "vault",
    summary: "Obtém um item do cofre Bitwarden por ID ou termo. Senhas/TOTP ficam ocultos salvo reveal: true.",
    mutates: false,
    inputSchema: z.object({
      idOrQuery: z.string().min(1).describe("UUID do item ou termo exato"),
      reveal: z.boolean().optional().default(false).describe("Se true, revela senha/TOTP/notas"),
    }),
    handler: async (input) => {
      const item = await runBwJson<Record<string, unknown>>([
        "get",
        "item",
        String(input.idOrQuery),
      ]);
      return redactVaultItem(item, Boolean(input.reveal));
    },
  },
  {
    name: "vault_create_item",
    category: "vault",
    summary: "Cadastra um novo item de Login no cofre Bitwarden. Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      name: z.string().min(1).describe("Nome do item no cofre"),
      username: z.string().optional().default(""),
      password: z.string().optional().describe("Se omitido, gera senha forte automaticamente"),
      uri: z.string().optional().describe("URL do serviço"),
      notes: z.string().optional().default(""),
      folderId: z.string().optional(),
      confirm: z.boolean().optional().describe("Obrigatório true após confirmação do usuário"),
    }),
    handler: async (input) => {
      requireWriteConfirmation("vault_create_item", Boolean(input.confirm));
      const password =
        typeof input.password === "string" && input.password.length > 0
          ? input.password
          : generateLocalSecret({ mode: "password", length: 24, symbols: true });
      const payload = {
        type: 1,
        name: String(input.name),
        notes: typeof input.notes === "string" ? input.notes : "",
        ...(input.folderId ? { folderId: String(input.folderId) } : {}),
        login: {
          username: typeof input.username === "string" ? input.username : "",
          password,
          uris: input.uri ? [{ match: null, uri: String(input.uri) }] : [],
        },
      };
      const { stdout: encoded } = await runCli("bw", ["encode"], JSON.stringify(payload));
      const created = await runBwJson<Record<string, unknown>>(["create", "item", encoded.trim()]);
      return redactVaultItem(created, false);
    },
  },
  {
    name: "vault_edit_item",
    category: "vault",
    summary: "Atualiza campos de um item existente no cofre Bitwarden. Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      id: z.string().min(1).describe("UUID do item no cofre"),
      name: z.string().optional(),
      username: z.string().optional(),
      password: z.string().optional(),
      notes: z.string().optional(),
      uri: z.string().optional(),
      confirm: z.boolean().optional().describe("Obrigatório true após confirmação do usuário"),
    }),
    handler: async (input) => {
      requireWriteConfirmation("vault_edit_item", Boolean(input.confirm));
      const existing = await runBwJson<Record<string, unknown>>(["get", "item", String(input.id)]);
      if (typeof input.name === "string") existing.name = input.name;
      if (typeof input.notes === "string") existing.notes = input.notes;
      const login = ((existing.login as Record<string, unknown>) ?? {}) as Record<string, unknown>;
      if (typeof input.username === "string") login.username = input.username;
      if (typeof input.password === "string") login.password = input.password;
      if (typeof input.uri === "string") login.uris = [{ match: null, uri: input.uri }];
      existing.login = login;
      const { stdout: encoded } = await runCli("bw", ["encode"], JSON.stringify(existing));
      const updated = await runBwJson<Record<string, unknown>>([
        "edit",
        "item",
        String(input.id),
        encoded.trim(),
      ]);
      return redactVaultItem(updated, false);
    },
  },
  {
    name: "vault_delete_item",
    category: "vault",
    summary: "Move um item do cofre para a lixeira (ou exclui permanentemente com confirmPermanent). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      id: z.string().min(1).describe("UUID do item"),
      permanent: z.boolean().optional().default(false),
      confirmPermanent: z.boolean().optional().default(false),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireWriteConfirmation("vault_delete_item", Boolean(input.confirm));
      const args = ["delete", "item", String(input.id)];
      if (input.permanent) {
        if (input.confirmPermanent !== true) {
          throw new Error("Exclusão permanente exige confirmPermanent: true além de confirm: true.");
        }
        args.push("-p");
      }
      await runCli("bw", args);
      return { deleted: true, id: String(input.id), permanent: Boolean(input.permanent) };
    },
  },
  {
    name: "sm_list_secrets",
    category: "secrets-manager",
    summary: "Lista segredos do Bitwarden Secrets Manager (bws secret list) com valores redigidos.",
    mutates: false,
    inputSchema: z.object({
      projectId: z.string().optional().describe("Filtrar por UUID do projeto"),
    }),
    handler: async (input) => {
      const secrets = await runBwsJson<Record<string, unknown>[]>(["secret", "list"]);
      const filtered = input.projectId
        ? secrets.filter((s) => s.projectId === input.projectId)
        : secrets;
      return filtered.map((s) => redactSecretItem(s, false));
    },
  },
  {
    name: "sm_get_secret",
    category: "secrets-manager",
    summary: "Obtém um segredo do Secrets Manager por UUID. Valor fica oculto salvo reveal: true.",
    mutates: false,
    inputSchema: z.object({
      secretId: z.string().min(1).describe("UUID do segredo"),
      reveal: z.boolean().optional().default(false),
    }),
    handler: async (input) => {
      const secret = await runBwsJson<Record<string, unknown>>([
        "secret",
        "get",
        String(input.secretId),
      ]);
      return redactSecretItem(secret, Boolean(input.reveal));
    },
  },
  {
    name: "sm_create_secret",
    category: "secrets-manager",
    summary: "Cria um novo segredo no Bitwarden Secrets Manager (bws secret create). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      key: z.string().min(1),
      value: z.string().min(1),
      projectId: z.string().min(1),
      note: z.string().optional(),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireWriteConfirmation("sm_create_secret", Boolean(input.confirm));
      const args = [
        "secret",
        "create",
        String(input.key),
        "--",
        String(input.value),
        String(input.projectId),
      ];
      if (typeof input.note === "string" && input.note.length > 0) {
        args.push("--note", input.note);
      }
      const created = await runBwsJson<Record<string, unknown>>(args);
      return redactSecretItem(created, false);
    },
  },
  {
    name: "sm_edit_secret",
    category: "secrets-manager",
    summary: "Edita/rotaciona um segredo existente no Secrets Manager (preserva histórico). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      secretId: z.string().min(1),
      key: z.string().optional(),
      value: z.string().optional(),
      note: z.string().optional(),
      projectId: z.string().optional(),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireWriteConfirmation("sm_edit_secret", Boolean(input.confirm));
      const args = ["secret", "edit", String(input.secretId)];
      if (typeof input.key === "string") args.push("--key", input.key);
      if (typeof input.value === "string") args.push("--value", input.value);
      if (typeof input.note === "string") args.push("--note", input.note);
      if (typeof input.projectId === "string") args.push("--project-id", input.projectId);
      const updated = await runBwsJson<Record<string, unknown>>(args);
      return redactSecretItem(updated, false);
    },
  },
  {
    name: "sm_delete_secret",
    category: "secrets-manager",
    summary: "Exclui permanentemente um segredo do Secrets Manager. Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      secretId: z.string().min(1),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireWriteConfirmation("sm_delete_secret", Boolean(input.confirm));
      await runCli("bws", ["secret", "delete", String(input.secretId)]);
      return { deleted: true, secretId: String(input.secretId) };
    },
  },
  {
    name: "vault_generate_password",
    category: "generator",
    summary: "Gera senha ou passphrase criptograficamente forte localmente (node:crypto).",
    mutates: false,
    inputSchema: z.object({
      mode: z.enum(["password", "passphrase"]).optional().default("password"),
      length: z.number().int().min(12).max(128).optional().default(24),
      symbols: z.boolean().optional().default(true),
      words: z.number().int().min(3).max(12).optional().default(4),
      separator: z.string().optional().default("-"),
    }),
    handler: async (input) => {
      const generated = generateLocalSecret({
        mode: (input.mode as "password" | "passphrase") ?? "password",
        length: typeof input.length === "number" ? input.length : 24,
        symbols: typeof input.symbols === "boolean" ? input.symbols : true,
        words: typeof input.words === "number" ? input.words : 4,
        separator: typeof input.separator === "string" ? input.separator : "-",
      });
      return { generated, mode: input.mode ?? "password" };
    },
  },
];

export function searchCatalog(query?: string) {
  const q = (query ?? "").toLowerCase().trim();
  return BITWARDEN_TOOLS.filter(
    (t) =>
      !q ||
      t.name.toLowerCase().includes(q) ||
      t.category.toLowerCase().includes(q) ||
      t.summary.toLowerCase().includes(q)
  ).map((t) => ({
    name: t.name,
    category: t.category,
    mutates: t.mutates,
    summary: t.summary,
  }));
}

export function describeTool(name: string) {
  const found = BITWARDEN_TOOLS.find((t) => t.name === name);
  if (!found) {
    throw new Error(`Ferramenta '${name}' não encontrada no catálogo.`);
  }
  return {
    name: found.name,
    category: found.category,
    mutates: found.mutates,
    summary: found.summary,
  };
}
