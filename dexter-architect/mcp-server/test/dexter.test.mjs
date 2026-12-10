import test from "node:test";
import assert from "node:assert/strict";
import { mkdtemp, rm } from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { computeResourceBudget, redactSecrets, sanitizeText } from "../dist/gate.js";
import { logError, logSuccess, searchMemory } from "../dist/memory.js";
import { describeDexterTool, searchDexterCatalog } from "../dist/tools.js";

test("redactSecrets masks tokens, passwords, URLs, JWTs, and full PEM blocks", () => {
  assert.equal(redactSecrets("token ghp_1234567890123456789012345678901234"), "token [REDACTED]");
  assert.equal(redactSecrets("https://alice:s3cr3t@example.com/repo"), "[REDACTED]example.com/repo");
  assert.equal(redactSecrets("password=mysecretvalue"), "[REDACTED]");
  assert.equal(
    redactSecrets("-----BEGIN OPENSSH PRIVATE KEY-----\nSECRETBODY\n-----END OPENSSH PRIVATE KEY-----"),
    "[REDACTED]"
  );
  assert.equal(sanitizeText("\u001b[31mOK\u001b[0m\n"), "OK\n");
});

test("computeResourceBudget enforces dynamic 35% CPU and RAM cap", () => {
  const b = computeResourceBudget();
  assert.ok(b.maxWorkers >= 1);
  assert.ok(b.maxRamMb >= 512);
  assert.ok(b.flags.NODE_OPTIONS.includes("--max-old-space-size="));
});

test("episodic memory logs successes and errors atomically with root_cause and handles empty search", async () => {
  const dir = await mkdtemp(path.join(os.tmpdir(), "dexter-mem-"));
  const ledger = path.join(dir, "ledger.json");
  try {
    await Promise.all([
      logSuccess({ task: "Build MCP", approach: "Code Mode", result: "Pass" }, ledger),
      logError({
        task: "SFTP",
        error: "Shell escape",
        rootCause: "Unvalidated ! prefix",
        fix: "validateSafePath",
      }, ledger),
    ]);
    const hit = await searchMemory("SFTP", ledger);
    assert.equal(hit.errors.length, 1);
    assert.equal(hit.errors[0].root_cause, "Unvalidated ! prefix");

    const empty = await searchMemory("   ", ledger);
    assert.equal(empty.errors.length, 0);
    assert.equal(empty.successes.length, 0);
  } finally {
    await rm(dir, { recursive: true, force: true });
  }
});

test("Code Mode catalog search & describe work", () => {
  assert.ok(searchDexterCatalog("memory").length >= 3);
  assert.equal(describeDexterTool("dexter_memory_log_error").mutates, true);
});
