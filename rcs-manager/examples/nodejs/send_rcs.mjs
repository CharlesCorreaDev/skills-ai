#!/usr/bin/env node
/**
 * Exemplo funcional de envio RCS (Google RBM API v1) em Node.js 20+ (fetch nativo + node:crypto).
 */
import { randomUUID } from "node:crypto";

const AGENT_ID = process.env.RBM_AGENT_ID || "";
const ACCESS_TOKEN = process.env.RBM_ACCESS_TOKEN || "";
const phone = process.argv[2] || "+5551999999999";

if (!AGENT_ID || !ACCESS_TOKEN) {
  console.error("Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.");
  process.exit(1);
}

const headers = {
  Authorization: `Bearer ${ACCESS_TOKEN}`,
  "Content-Type": "application/json",
};

const encodedPhone = encodeURIComponent(phone);
const capUrl = `https://rcsbusinessmessaging.googleapis.com/v1/phones/${encodedPhone}/capabilities?requestId=${randomUUID()}&agentId=${encodeURIComponent(AGENT_ID)}`;
const capRes = await fetch(capUrl, { headers, signal: AbortSignal.timeout(20_000) });
const capText = await capRes.text();
let cap = {};
try { cap = capText ? JSON.parse(capText) : {}; } catch { /* non-json error */ }

if (!capRes.ok || !cap.rbmEnabled) {
  console.log(`Aparelho ${phone} sem suporte RCS (HTTP ${capRes.status}). Acionar fallback SMS.`);
  process.exit(0);
}

const msgUrl = `https://rcsbusinessmessaging.googleapis.com/v1/phones/${encodedPhone}/agentMessages?messageId=${randomUUID()}&agentId=${encodeURIComponent(AGENT_ID)}`;
const payload = {
  contentMessage: {
    richCard: {
      standaloneCard: {
        cardOrientation: "VERTICAL",
        cardContent: {
          title: "Oferta Exclusiva",
          description: "Frete grátis hoje no seu pedido.",
          suggestions: [
            {
              action: {
                text: "Ver catálogo",
                postbackData: "OPEN_CATALOG",
                openUrlAction: { url: "https://loja.exemplo.com" },
              },
            },
          ],
        },
      },
    },
  },
};

const sendRes = await fetch(msgUrl, {
  method: "POST",
  headers,
  body: JSON.stringify(payload),
  signal: AbortSignal.timeout(20_000),
});
const sendText = await sendRes.text();
let sendBody = sendText;
try { sendBody = sendText ? JSON.parse(sendText) : {}; } catch { /* raw */ }
console.log("HTTP", sendRes.status, sendBody);
if (!sendRes.ok) process.exit(1);
