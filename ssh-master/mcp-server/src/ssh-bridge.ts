import { execFile } from "node:child_process";
import { appendFile, mkdir, readFile } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { promisify } from "node:util";
import { maskPrivateKeys, validateSafeHostOrAlias, validateSafePath } from "./gate.js";

const execFileAsync = promisify(execFile);
const TIMEOUT_MS = 20_000;
const MAX_BUFFER = 4 * 1024 * 1024;

export function getSshDir(): string {
  return path.join(os.homedir(), ".ssh");
}

export async function runSshBin(bin: string, args: string[], stdinText?: string) {
  try {
    const child = execFileAsync(bin, args, {
      timeout: TIMEOUT_MS,
      maxBuffer: MAX_BUFFER,
      windowsHide: true,
    });
    if (stdinText !== undefined && child.child.stdin) {
      child.child.stdin.write(stdinText);
      child.child.stdin.end();
    }
    const { stdout, stderr } = await child;
    return {
      stdout: maskPrivateKeys(stdout),
      stderr: maskPrivateKeys(stderr),
    };
  } catch (err: unknown) {
    const e = err as { message?: string; stdout?: string; stderr?: string; code?: string };
    if (e.code === "ENOENT") {
      throw new Error(`Binário '${bin}' não encontrado no PATH.`);
    }
    throw new Error(
      `Falha em '${bin}': ${maskPrivateKeys(e.stderr || e.stdout || e.message || "erro")}`
    );
  }
}

export async function listConfiguredHosts() {
  const configPath = path.join(getSshDir(), "config");
  try {
    const raw = await readFile(configPath, "utf8");
    const hosts: Array<Record<string, string>> = [];
    let current: Record<string, string> | null = null;
    for (const rawLine of raw.split(/\r?\n/)) {
      const line = rawLine.trim();
      if (!line || line.startsWith("#")) continue;
      const [key, ...rest] = line.split(/\s+/);
      const val = rest.join(" ");
      if (key.toLowerCase() === "host") {
        if (current) hosts.push(current);
        current = { host: val };
      } else if (current) {
        current[key] = val;
      }
    }
    if (current) hosts.push(current);
    return { configPath, hosts };
  } catch {
    return { configPath, hosts: [] };
  }
}

export async function appendHostConfig(input: {
  alias: string;
  hostName: string;
  user: string;
  port?: number;
  identityFile?: string;
  proxyJump?: string;
  cloudflared?: boolean;
}) {
  const alias = validateSafeHostOrAlias(input.alias);
  const hostName = validateSafeHostOrAlias(input.hostName);
  const user = validateSafeHostOrAlias(input.user);
  const sshDir = getSshDir();
  await mkdir(sshDir, { recursive: true, mode: 0o700 });
  const configPath = path.join(sshDir, "config");

  const lines = [
    "",
    `Host ${alias}`,
    `  HostName ${hostName}`,
    `  User ${user}`,
    `  Port ${input.port ?? 22}`,
    `  IdentitiesOnly yes`,
    `  ServerAliveInterval 60`,
  ];
  if (input.identityFile) lines.push(`  IdentityFile ${validateSafePath(input.identityFile)}`);
  if (input.proxyJump) lines.push(`  ProxyJump ${validateSafeHostOrAlias(input.proxyJump)}`);
  if (input.cloudflared) lines.push(`  ProxyCommand cloudflared access ssh --hostname %h`);

  await appendFile(configPath, lines.join("\n") + "\n", { encoding: "utf8", mode: 0o600 });
  return { added: alias, configPath };
}
