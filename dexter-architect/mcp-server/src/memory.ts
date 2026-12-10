import { chmod, mkdir, readFile, rename, unlink, writeFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { redactSecrets, sanitizeText } from "./gate.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const DEFAULT_LEDGER = path.resolve(__dirname, "..", "..", ".dexter-memory", "ledger.json");

export interface SuccessEntry {
  timestamp: string;
  task: string;
  approach: string;
  result: string;
}

export interface ErrorEntry {
  timestamp: string;
  task: string;
  error: string;
  root_cause: string;
  fix: string;
}

export interface Ledger {
  successes: SuccessEntry[];
  errors: ErrorEntry[];
}

let writeQueue: Promise<void> = Promise.resolve();

function withLock<T>(fn: () => Promise<T>): Promise<T> {
  const next = writeQueue.then(fn, fn);
  writeQueue = next.then(
    () => undefined,
    () => undefined
  );
  return next;
}

export async function loadLedger(ledgerPath = DEFAULT_LEDGER): Promise<Ledger> {
  try {
    const raw = await readFile(ledgerPath, "utf8");
    const parsed = JSON.parse(raw) as { successes?: unknown; errors?: unknown };
    const successes = Array.isArray(parsed.successes) ? (parsed.successes as SuccessEntry[]) : [];
    const errors = Array.isArray(parsed.errors)
      ? parsed.errors.map((e) => {
          const item = e as Record<string, unknown>;
          return {
            timestamp: String(item.timestamp ?? ""),
            task: String(item.task ?? ""),
            error: String(item.error ?? ""),
            root_cause: String(item.root_cause ?? item.rootCause ?? ""),
            fix: String(item.fix ?? ""),
          };
        })
      : [];
    return { successes, errors };
  } catch {
    return { successes: [], errors: [] };
  }
}

export async function saveLedger(ledger: Ledger, ledgerPath = DEFAULT_LEDGER): Promise<void> {
  const dir = path.dirname(ledgerPath);
  await mkdir(dir, { recursive: true, mode: 0o700 });
  const tmpPath = `${ledgerPath}.${process.pid}.${Date.now()}.tmp`;
  try {
    await writeFile(tmpPath, JSON.stringify(ledger, null, 2), { encoding: "utf8", mode: 0o600 });
    await chmod(tmpPath, 0o600).catch(() => {});
    await rename(tmpPath, ledgerPath);
  } catch (err) {
    await unlink(tmpPath).catch(() => {});
    throw err;
  }
}

export async function logSuccess(
  input: { task: string; approach: string; result: string },
  ledgerPath = DEFAULT_LEDGER
) {
  return withLock(async () => {
    const ledger = await loadLedger(ledgerPath);
    const entry: SuccessEntry = {
      timestamp: new Date().toISOString(),
      task: redactSecrets(input.task),
      approach: redactSecrets(input.approach),
      result: redactSecrets(input.result),
    };
    ledger.successes.push(entry);
    await saveLedger(ledger, ledgerPath);
    return entry;
  });
}

export async function logError(
  input: { task: string; error: string; rootCause: string; fix: string },
  ledgerPath = DEFAULT_LEDGER
) {
  return withLock(async () => {
    const ledger = await loadLedger(ledgerPath);
    const entry: ErrorEntry = {
      timestamp: new Date().toISOString(),
      task: redactSecrets(input.task),
      error: redactSecrets(input.error),
      root_cause: redactSecrets(input.rootCause),
      fix: redactSecrets(input.fix),
    };
    ledger.errors.push(entry);
    await saveLedger(ledger, ledgerPath);
    return entry;
  });
}

export async function searchMemory(query: string, ledgerPath = DEFAULT_LEDGER) {
  const cleanQuery = sanitizeText(query).trim();
  if (!cleanQuery) {
    return { query: cleanQuery, successes: [], errors: [] };
  }
  const ledger = await loadLedger(ledgerPath);
  const q = cleanQuery.toLowerCase();
  return {
    query: cleanQuery,
    successes: ledger.successes.filter((e) => JSON.stringify(e).toLowerCase().includes(q)),
    errors: ledger.errors.filter((e) => JSON.stringify(e).toLowerCase().includes(q)),
  };
}
