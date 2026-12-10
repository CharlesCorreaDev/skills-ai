const REDACTED = "***REDACTED***";
const SENSITIVE_ENV = ["RBM_ACCESS_TOKEN", "RBM_SERVICE_ACCOUNT_JSON"];

export function sanitizeText(input: string): string {
  const withoutAnsi = input.replace(/\x1B\[[0-9;?]*[ -/]*[@-~]/g, "");
  return withoutAnsi.replace(/[\x00-\x08\x0B-\x1F\x7F-\x9F]/g, "");
}

export function redactEnvSecrets(text: string): string {
  let out = sanitizeText(text);
  for (const key of SENSITIVE_ENV) {
    const val = process.env[key];
    if (val && val.length >= 4) {
      out = out.split(val).join(REDACTED);
    }
  }
  return out;
}

export function normalizeE164(raw: string): string {
  let digits = raw.replace(/\D+/g, "");
  if (digits.startsWith("00")) digits = digits.slice(2);
  if ((digits.length === 10 || digits.length === 11) && !digits.startsWith("55")) {
    digits = `55${digits}`;
  }
  if (digits.length < 10 || digits.length > 15) {
    throw new Error(`Número E.164 inválido: '${raw}'. Esperado entre 10 e 15 dígitos.`);
  }
  return `+${digits}`;
}

export function requireSendConfirmation(action: string, confirm?: boolean): void {
  if (confirm !== true) {
    throw new Error(
      `Confirmação obrigatória para '${action}'. Revise destinatário, custo e conteúdo com o usuário e reenvie com confirm: true.`
    );
  }
}

export function validateSuggestionText(label: string): void {
  if (label.length > 25) {
    throw new Error(`Texto de botão/chip excede o limite RBM de 25 caracteres: '${label}' (${label.length}).`);
  }
}
