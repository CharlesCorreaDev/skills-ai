const PRIVATE_KEY_MARKERS = [
  "-----BEGIN OPENSSH PRIVATE KEY-----",
  "-----BEGIN RSA PRIVATE KEY-----",
  "-----BEGIN EC PRIVATE KEY-----",
  "-----BEGIN DSA PRIVATE KEY-----",
  "-----BEGIN ENCRYPTED PRIVATE KEY-----",
  "-----BEGIN PRIVATE KEY-----",
  "PuTTY-User-Key-File-",
];

export function sanitizeText(input: string): string {
  const withoutAnsi = input.replace(/\x1B\[[0-9;?]*[ -/]*[@-~]/g, "");
  return withoutAnsi.replace(/[\x00-\x08\x0B-\x1F\x7F-\x9F]/g, "");
}

export function maskPrivateKeys(text: string): string {
  const out = sanitizeText(text);
  for (const marker of PRIVATE_KEY_MARKERS) {
    if (out.includes(marker)) {
      return "***REDACTED_PRIVATE_KEY***";
    }
  }
  return out;
}

export function requireConfirmation(action: string, confirm?: boolean): void {
  if (process.env.SSH_READ_ONLY === "true") {
    throw new Error(`Operação bloqueada (${action}): SSH_READ_ONLY=true está ativo.`);
  }
  if (confirm !== true) {
    throw new Error(
      `Confirmação obrigatória para '${action}'. Revise alvo/comando com o usuário e reenvie com confirm: true.`
    );
  }
}

export function validateSafeHostOrAlias(value: string): string {
  const trimmed = value.trim();
  if (!trimmed || !/^[a-zA-Z0-9._@-]+$/.test(trimmed)) {
    throw new Error(`Host/alias inválido: '${value}'. Use apenas [a-zA-Z0-9._@-].`);
  }
  if (trimmed.startsWith("-")) {
    throw new Error(`Host/alias não pode começar com '-': '${value}'.`);
  }
  return trimmed;
}

/**
 * Validates file paths used in SFTP batch commands, SCP args, ssh-keygen, and ~/.ssh/config
 * to prevent newline injection, SFTP '!' shell escapes, and leading-dash option injection.
 */
export function validateSafePath(value: string): string {
  const trimmed = value.trim();
  if (!trimmed) {
    throw new Error("Caminho de arquivo não pode ser vazio.");
  }
  if (/[\r\n\0"';`]/.test(trimmed)) {
    throw new Error(`Caminho contém caracteres proibidos: '${value}'.`);
  }
  if (trimmed.startsWith("-") || trimmed.startsWith("!")) {
    throw new Error(`Caminho não pode iniciar com '-' ou '!': '${value}'.`);
  }
  return trimmed;
}

export function auditSshdConfigText(content: string): {
  score: string;
  findings: Array<{ directive: string; status: "ok" | "warn"; recommendation: string }>;
} {
  const lines = content
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter((l) => l && !l.startsWith("#"));

  const getVal = (key: string): string | null => {
    const match = lines.find((l) => l.toLowerCase().startsWith(key.toLowerCase() + " "));
    return match ? match.split(/\s+/).slice(1).join(" ").trim() : null;
  };

  const checks: Array<{ directive: string; expected: string; recommendation: string }> = [
    { directive: "PermitRootLogin", expected: "no", recommendation: "Defina 'PermitRootLogin no' e use usuário com sudo." },
    { directive: "PasswordAuthentication", expected: "no", recommendation: "Defina 'PasswordAuthentication no' para exigir chaves Ed25519." },
    { directive: "PermitEmptyPasswords", expected: "no", recommendation: "Defina 'PermitEmptyPasswords no'." },
    { directive: "PubkeyAuthentication", expected: "yes", recommendation: "Defina 'PubkeyAuthentication yes'." },
    { directive: "KbdInteractiveAuthentication", expected: "no", recommendation: "Defina 'KbdInteractiveAuthentication no'." },
    { directive: "X11Forwarding", expected: "no", recommendation: "Defina 'X11Forwarding no' em servidores headless." },
    { directive: "AllowAgentForwarding", expected: "no", recommendation: "Defina 'AllowAgentForwarding no' (prefira ProxyJump)." },
  ];

  const findings = checks.map((c) => {
    const val = getVal(c.directive);
    const ok = val !== null && val.toLowerCase() === c.expected;
    return {
      directive: c.directive,
      status: (ok ? "ok" : "warn") as "ok" | "warn",
      recommendation: ok ? `${c.directive} ${val} (seguro)` : `${c.recommendation} (atual: ${val ?? "não definido"})`,
    };
  });

  const okCount = findings.filter((f) => f.status === "ok").length;
  return { score: `${okCount}/${findings.length}`, findings };
}
