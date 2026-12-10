const REDACTED = "***REDACTED***";

const SENSITIVE_ENV_KEYS = [
  "BW_SESSION",
  "BWS_ACCESS_TOKEN",
  "BW_CLIENTSECRET",
  "BW_PASSWORD",
  "BITWARDEN_MASTER_PASSWORD",
];

/**
 * Strips ANSI escape codes and C0/C1 control characters (preserving \n and \t)
 * to mitigate prompt injection from untrusted vault item names or notes.
 */
export function sanitizeText(input: string): string {
  const withoutAnsi = input.replace(/\x1B\[[0-9;?]*[ -/]*[@-~]/g, "");
  return withoutAnsi.replace(/[\x00-\x08\x0B-\x1F\x7F-\x9F]/g, "");
}

/**
 * Masks any sensitive environment variable values that might appear in stderr/stdout.
 */
export function redactEnvSecrets(text: string): string {
  let out = sanitizeText(text);
  for (const key of SENSITIVE_ENV_KEYS) {
    const val = process.env[key];
    if (val && val.length >= 4) {
      out = out.split(val).join(REDACTED);
    }
  }
  return out;
}

/**
 * Redacts sensitive fields from a Bitwarden Password Manager item unless reveal=true.
 */
export function redactVaultItem(
  item: Record<string, unknown>,
  reveal = false
): Record<string, unknown> {
  if (reveal) return item;
  const clone: Record<string, unknown> = structuredClone(item);

  if (typeof clone.notes === "string" && clone.notes.length > 0) {
    clone.notes = REDACTED;
  }

  if (clone.login && typeof clone.login === "object") {
    const login = clone.login as Record<string, unknown>;
    if (typeof login.password === "string" && login.password.length > 0) {
      login.password = REDACTED;
    }
    if (typeof login.totp === "string" && login.totp.length > 0) {
      login.totp = REDACTED;
    }
  }

  if (clone.card && typeof clone.card === "object") {
    const card = clone.card as Record<string, unknown>;
    if (typeof card.number === "string" && card.number.length > 0) {
      card.number = REDACTED;
    }
    if (typeof card.code === "string" && card.code.length > 0) {
      card.code = REDACTED;
    }
  }

  if (Array.isArray(clone.fields)) {
    clone.fields = clone.fields.map((f) => {
      if (f && typeof f === "object") {
        const field = { ...(f as Record<string, unknown>) };
        if (field.type === 1 && typeof field.value === "string" && field.value.length > 0) {
          field.value = REDACTED;
        }
        return field;
      }
      return f;
    });
  }

  return clone;
}

/**
 * Redacts the secret value from a Bitwarden Secrets Manager secret unless reveal=true.
 */
export function redactSecretItem(
  secret: Record<string, unknown>,
  reveal = false
): Record<string, unknown> {
  if (reveal) return secret;
  const clone: Record<string, unknown> = structuredClone(secret);
  if (typeof clone.value === "string" && clone.value.length > 0) {
    clone.value = REDACTED;
  }
  return clone;
}

/**
 * Enforces Gate Pattern write confirmation and optional read-only lock.
 */
export function requireWriteConfirmation(action: string, confirm?: boolean): void {
  if (process.env.BITWARDEN_READ_ONLY === "true") {
    throw new Error(
      `Operação bloqueada (${action}): BITWARDEN_READ_ONLY=true está ativo no ambiente.`
    );
  }
  if (confirm !== true) {
    throw new Error(
      `Confirmação obrigatória para '${action}'. Peça autorização explícita ao usuário e reenvie com confirm: true.`
    );
  }
}
