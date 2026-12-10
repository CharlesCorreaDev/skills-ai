import test from "node:test";
import assert from "node:assert/strict";
import {
  normalizeE164,
  redactEnvSecrets,
  requireSendConfirmation,
  sanitizeText,
  validateSuggestionText,
} from "../dist/gate.js";
import { createHmac } from "node:crypto";
import { buildCarouselPayload, buildRichCardPayload, verifyWebhookSignature } from "../dist/rbm-client.js";
import { describeRcsTool, searchRcsCatalog } from "../dist/tools.js";

test("normalizeE164 formats Brazilian and international numbers", () => {
  assert.equal(normalizeE164("(51) 99999-9999"), "+5551999999999");
  assert.equal(normalizeE164("00351912345678"), "+351912345678");
  assert.throws(() => normalizeE164("123"), /inválido/);
});

test("sanitizeText and redactEnvSecrets clean ANSI and mask RBM_ACCESS_TOKEN", () => {
  process.env.RBM_ACCESS_TOKEN = "rbm-secret-token-999";
  try {
    assert.equal(
      redactEnvSecrets("\u001b[31mErr\u001b[0m rbm-secret-token-999"),
      "Err ***REDACTED***"
    );
    assert.equal(sanitizeText("A\u0007B\nC"), "AB\nC");
  } finally {
    delete process.env.RBM_ACCESS_TOKEN;
  }
});

test("requireSendConfirmation enforces confirm: true", () => {
  assert.throws(() => requireSendConfirmation("rcs_send_message", false), /Confirmação obrigatória/);
  assert.doesNotThrow(() => requireSendConfirmation("rcs_send_message", true));
});

test("buildRichCardPayload validates 25-char suggestion limit", () => {
  assert.throws(
    () => validateSuggestionText("Texto com muito mais de vinte e cinco caracteres"),
    /25 caracteres/
  );
  const card = buildRichCardPayload({
    title: "Fatura",
    description: "Pague via Pix",
    suggestions: [{ label: "Pagar", postbackData: "PAY" }],
  });
  assert.equal(card.richCard.standaloneCard.cardContent.title, "Fatura");
});

test("Code Mode catalog search & describe work", () => {
  assert.ok(searchRcsCatalog("billing").length >= 1);
  assert.equal(describeRcsTool("rcs_send_message").mutates, true);
});

test("buildCarouselPayload and verifyWebhookSignature work accurately", () => {
  const carousel = buildCarouselPayload({
    cards: [
      { title: "Card 1", suggestions: [{ label: "Ver", postbackData: "C1" }] },
      { title: "Card 2", suggestions: [{ label: "Ver", postbackData: "C2" }] },
    ],
  });
  assert.equal(carousel.richCard.carouselCard.cardContents.length, 2);

  const raw = JSON.stringify({ eventType: "DELIVERED" });
  const b64 = Buffer.from(raw, "utf8").toString("base64");
  const token = "my-client-token";
  const sig = createHmac("sha512", token).update(Buffer.from(b64, "base64")).digest("base64");
  assert.equal(verifyWebhookSignature(b64, sig, token), true);
  assert.equal(verifyWebhookSignature(b64, "bad-sig", token), false);
});
