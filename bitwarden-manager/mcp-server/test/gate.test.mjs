import test from "node:test";
import assert from "node:assert/strict";
import {
  redactEnvSecrets,
  redactSecretItem,
  redactVaultItem,
  requireWriteConfirmation,
  sanitizeText,
} from "../dist/gate.js";
import { describeTool, searchCatalog } from "../dist/tools.js";
import { generateLocalSecret } from "../dist/cli-bridge.js";

test("sanitizeText removes ANSI and C0/C1 control chars while keeping newlines", () => {
  const dirty = "\u001b[31mAlert\u001b[0m\u0007\u009bOK\nLine2";
  assert.equal(sanitizeText(dirty), "AlertOK\nLine2");
});

test("redactVaultItem masks password, totp, notes, and hidden custom fields by default", () => {
  const sample = {
    id: "123",
    name: "GitHub",
    notes: "secret note",
    login: { username: "dev", password: "my-password", totp: "JBSWY3DPEHPK3PXP" },
    fields: [
      { name: "public", value: "visible", type: 0 },
      { name: "api_key", value: "hidden-val", type: 1 },
    ],
  };
  const redacted = redactVaultItem(sample, false);
  assert.equal(redacted.notes, "***REDACTED***");
  assert.equal(redacted.login.password, "***REDACTED***");
  assert.equal(redacted.login.totp, "***REDACTED***");
  assert.equal(redacted.fields[0].value, "visible");
  assert.equal(redacted.fields[1].value, "***REDACTED***");

  const revealed = redactVaultItem(sample, true);
  assert.equal(revealed.login.password, "my-password");
});

test("redactSecretItem masks Secrets Manager value unless reveal=true", () => {
  const sec = { id: "s1", key: "DB_PASS", value: "super-secret" };
  assert.equal(redactSecretItem(sec, false).value, "***REDACTED***");
  assert.equal(redactSecretItem(sec, true).value, "super-secret");
});

test("requireWriteConfirmation blocks writes without confirm: true or in read-only mode", () => {
  assert.throws(() => requireWriteConfirmation("vault_create_item", false), /Confirmação obrigatória/);
  assert.doesNotThrow(() => requireWriteConfirmation("vault_create_item", true));

  process.env.BITWARDEN_READ_ONLY = "true";
  try {
    assert.throws(() => requireWriteConfirmation("vault_create_item", true), /BITWARDEN_READ_ONLY/);
  } finally {
    delete process.env.BITWARDEN_READ_ONLY;
  }
});

test("redactEnvSecrets masks active BW_SESSION from error strings", () => {
  process.env.BW_SESSION = "test-session-secret-xyz";
  try {
    assert.equal(
      redactEnvSecrets("Failed with token test-session-secret-xyz"),
      "Failed with token ***REDACTED***"
    );
  } finally {
    delete process.env.BW_SESSION;
  }
});

test("Code Mode catalog search & describe work without CLI", () => {
  const sm = searchCatalog("secrets-manager");
  assert.ok(sm.length >= 4);
  assert.equal(describeTool("sm_create_secret").mutates, true);
});

test("generateLocalSecret creates strong password and passphrase", () => {
  const pwd = generateLocalSecret({ mode: "password", length: 24, symbols: true });
  assert.equal(pwd.length, 24);
  const phrase = generateLocalSecret({ mode: "passphrase", words: 4, separator: "-" });
  assert.equal(phrase.split("-").length, 4);
});
