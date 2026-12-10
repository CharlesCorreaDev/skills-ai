import os from "node:os";

const SECRET_PATTERNS = [
  /-----BEGIN\s+[A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END\s+[A-Z0-9 ]*PRIVATE KEY-----/g,
  /-----BEGIN\s+[A-Z0-9 ]*PRIVATE KEY-----/g,
  /sk-[A-Za-z0-9_-]{20,}/g,
  /gh[pousr]_[A-Za-z0-9]{30,}/g,
  /glpat-[A-Za-z0-9_-]{20,}/g,
  /xox[baprs]-[0-9a-zA-Z-]{10,}/g,
  /AIza[0-9A-Za-z_-]{35}/g,
  /AKIA[0-9A-Z]{16}/g,
  /\beyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\b/g,
  /https?:\/\/[^:\s/@]+:[^@\s]+@/g,
  /(?:password|passwd|pwd|senha|token|api[_-]?key|secret)\s*[:=]\s*["']?[^\s"']+/gi,
  /Bearer\s+[A-Za-z0-9._~+/=-]+/g,
];

export function sanitizeText(input: string): string {
  const withoutAnsi = input.replace(/\x1B\[[0-9;?]*[ -/]*[@-~]/g, "");
  return withoutAnsi.replace(/[\x00-\x08\x0B-\x1F\x7F-\x9F]/g, "");
}

export function redactSecrets(input: string): string {
  let out = sanitizeText(input);
  for (const pat of SECRET_PATTERNS) {
    out = out.replace(pat, "[REDACTED]");
  }
  return out;
}

export function computeResourceBudget() {
  const logicalCpus = Math.max(1, os.cpus().length);
  const totalRamMb = Math.floor(os.totalmem() / (1024 * 1024));
  const maxWorkers = Math.max(1, Math.floor(logicalCpus * 0.35));
  const maxRamMb = Math.max(512, Math.floor(totalRamMb * 0.35));
  return {
    logicalCpus,
    totalRamMb,
    maxWorkers,
    maxRamMb,
    flags: {
      makeJobs: `-j${maxWorkers}`,
      GOMAXPROCS: String(maxWorkers),
      NODE_OPTIONS: `--max-old-space-size=${maxRamMb}`,
    },
  };
}
