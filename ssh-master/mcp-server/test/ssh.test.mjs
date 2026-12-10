import test from "node:test";
import assert from "node:assert/strict";
import {
  auditSshdConfigText,
  maskPrivateKeys,
  requireConfirmation,
  sanitizeText,
  validateSafeHostOrAlias,
  validateSafePath,
} from "../dist/gate.js";
import { describeSshTool, searchSshCatalog } from "../dist/tools.js";

test("maskPrivateKeys redacts OpenSSH, RSA, Encrypted, and PuTTY private key headers", () => {
  assert.equal(maskPrivateKeys("-----BEGIN OPENSSH PRIVATE KEY-----\nabc"), "***REDACTED_PRIVATE_KEY***");
  assert.equal(maskPrivateKeys("-----BEGIN ENCRYPTED PRIVATE KEY-----\nabc"), "***REDACTED_PRIVATE_KEY***");
  assert.equal(maskPrivateKeys("PuTTY-User-Key-File-3: ssh-ed25519"), "***REDACTED_PRIVATE_KEY***");
  assert.equal(maskPrivateKeys("ssh-ed25519 AAAA..."), "ssh-ed25519 AAAA...");
  assert.equal(sanitizeText("\u001b[31mOK\u001b[0m\n"), "OK\n");
});

test("requireConfirmation enforces confirm: true and SSH_READ_ONLY", () => {
  assert.throws(() => requireConfirmation("ssh_exec", false), /Confirmação obrigatória/);
  assert.doesNotThrow(() => requireConfirmation("ssh_exec", true));

  process.env.SSH_READ_ONLY = "true";
  try {
    assert.throws(() => requireConfirmation("ssh_exec", true), /SSH_READ_ONLY/);
  } finally {
    delete process.env.SSH_READ_ONLY;
  }
});

test("validateSafeHostOrAlias rejects option injection and invalid chars", () => {
  assert.equal(validateSafeHostOrAlias("ubuntu@203.0.113.10"), "ubuntu@203.0.113.10");
  assert.throws(() => validateSafeHostOrAlias("-oBadOption"), /começar com/);
  assert.throws(() => validateSafeHostOrAlias("host;rm -rf /"), /inválido/);
});

test("validateSafePath blocks SFTP batch injection, newlines, and leading dashes", () => {
  assert.equal(validateSafePath("/var/www/app.tar.gz"), "/var/www/app.tar.gz");
  assert.throws(() => validateSafePath("/tmp/a\n!rm -rf /"), /proibidos/);
  assert.throws(() => validateSafePath("!whoami"), /iniciar com/);
  assert.throws(() => validateSafePath("-oProxyCommand=bad"), /iniciar com/);
});

test("auditSshdConfigText scores hardened and weak configs", () => {
  const hardened = `
PermitRootLogin no
PasswordAuthentication no
PermitEmptyPasswords no
PubkeyAuthentication yes
KbdInteractiveAuthentication no
X11Forwarding no
AllowAgentForwarding no
`;
  assert.equal(auditSshdConfigText(hardened).score, "7/7");

  const weak = "PermitRootLogin yes\nPasswordAuthentication yes\n";
  assert.equal(auditSshdConfigText(weak).score, "0/7");
});

test("Code Mode catalog search & describe work", () => {
  assert.ok(searchSshCatalog("audit").length >= 1);
  assert.equal(describeSshTool("ssh_exec").mutates, true);
});
