import { execFile } from "node:child_process";
import { randomInt } from "node:crypto";
import { promisify } from "node:util";
import { redactEnvSecrets } from "./gate.js";

const execFileAsync = promisify(execFile);
const CLI_TIMEOUT_MS = 20_000;
const MAX_BUFFER = 4 * 1024 * 1024;

export interface CliResult {
  stdout: string;
  stderr: string;
}

/**
 * Executes a Bitwarden CLI binary safely via execFile (no shell interpolation).
 */
export async function runCli(
  bin: "bw" | "bws",
  args: string[],
  stdinText?: string
): Promise<CliResult> {
  try {
    const child = execFileAsync(bin, args, {
      timeout: CLI_TIMEOUT_MS,
      maxBuffer: MAX_BUFFER,
      env: process.env,
      windowsHide: true,
    });
    if (stdinText !== undefined && child.child.stdin) {
      child.child.stdin.write(stdinText);
      child.child.stdin.end();
    }
    const { stdout, stderr } = await child;
    return {
      stdout: redactEnvSecrets(stdout),
      stderr: redactEnvSecrets(stderr),
    };
  } catch (err: unknown) {
    const e = err as { message?: string; stderr?: string; stdout?: string; code?: string };
    if (e.code === "ENOENT") {
      throw new Error(
        `Binário '${bin}' não encontrado no PATH. Instale o CLI oficial do Bitwarden (${bin}) e tente novamente.`
      );
    }
    const detail = redactEnvSecrets(e.stderr || e.stdout || e.message || "Erro desconhecido");
    throw new Error(`Falha ao executar '${bin} ${args[0] ?? ""}': ${detail}`);
  }
}

export async function runBwJson<T = unknown>(args: string[], stdinText?: string): Promise<T> {
  const { stdout } = await runCli("bw", args, stdinText);
  return JSON.parse(stdout) as T;
}

export async function runBwsJson<T = unknown>(args: string[]): Promise<T> {
  const finalArgs = args.includes("--output") ? args : [...args, "--output", "json"];
  const { stdout } = await runCli("bws", finalArgs);
  return JSON.parse(stdout) as T;
}

/**
 * Generates a strong password or passphrase using Node's CSPRNG (zero external dependency).
 */
export function generateLocalSecret(opts: {
  mode: "password" | "passphrase";
  length?: number;
  symbols?: boolean;
  words?: number;
  separator?: string;
}): string {
  if (opts.mode === "passphrase") {
    const wordsCount = Math.max(3, Math.min(12, opts.words ?? 4));
    const sep = opts.separator ?? "-";
    const wordlist = [
      "amber", "anchor", "atlas", "aurora", "beacon", "breeze", "canyon", "cipher",
      "cobalt", "comet", "copper", "coral", "delta", "ember", "falcon", "fjord",
      "forest", "galaxy", "glacier", "granite", "harbor", "horizon", "indigo", "island",
      "jasper", "kestrel", "lagoon", "lantern", "meadow", "meteor", "nebula", "nimbus",
      "obsidian", "ocean", "onyx", "orbit", "osprey", "pebble", "phoenix", "pioneer",
      "quartz", "quasar", "raven", "redwood", "river", "saffron", "shield", "silver",
      "solstice", "spruce", "summit", "timber", "topaz", "tundra", "umbra", "valley",
      "velvet", "vertex", "voyager", "whisper", "willow", "zenith", "zephyr", "zircon",
    ];
    const picked: string[] = [];
    for (let i = 0; i < wordsCount; i++) {
      picked.push(wordlist[randomInt(wordlist.length)]);
    }
    return picked.join(sep);
  }

  const length = Math.max(12, Math.min(128, opts.length ?? 24));
  const useSymbols = opts.symbols ?? true;
  const lower = "abcdefghijkmnopqrstuvwxyz";
  const upper = "ABCDEFGHJKLMNPQRSTUVWXYZ";
  const digits = "23456789";
  const syms = "!@#$%^&*()-_=+[]{}";
  const charset = lower + upper + digits + (useSymbols ? syms : "");
  const chars = [
    lower[randomInt(lower.length)],
    upper[randomInt(upper.length)],
    digits[randomInt(digits.length)],
    ...(useSymbols ? [syms[randomInt(syms.length)]] : []),
  ];
  while (chars.length < length) {
    chars.push(charset[randomInt(charset.length)]);
  }
  for (let i = chars.length - 1; i > 0; i--) {
    const j = randomInt(i + 1);
    [chars[i], chars[j]] = [chars[j], chars[i]];
  }
  return chars.join("");
}
