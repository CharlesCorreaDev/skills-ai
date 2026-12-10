import { createHmac, randomUUID, timingSafeEqual } from "node:crypto";
import { normalizeE164, redactEnvSecrets, validateSuggestionText } from "./gate.js";

const REGION_BASE: Record<string, string> = {
  global: "https://rcsbusinessmessaging.googleapis.com",
  us: "https://us-rcsbusinessmessaging.googleapis.com",
  europe: "https://europe-rcsbusinessmessaging.googleapis.com",
  asia: "https://asia-rcsbusinessmessaging.googleapis.com",
};

export function getRbmConfig() {
  const region = (process.env.RBM_REGION || "global").toLowerCase();
  const baseUrl = REGION_BASE[region] || REGION_BASE.global;
  return {
    baseUrl,
    region,
    agentId: process.env.RBM_AGENT_ID || "",
    accessToken: process.env.RBM_ACCESS_TOKEN || "",
  };
}

export async function rbmFetch(method: "GET" | "POST" | "DELETE", path: string, body?: unknown) {
  const cfg = getRbmConfig();
  if (!cfg.agentId || !cfg.accessToken) {
    throw new Error("Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN nas variáveis de ambiente do servidor MCP.");
  }
  const res = await fetch(`${cfg.baseUrl}${path}`, {
    method,
    headers: {
      Authorization: `Bearer ${cfg.accessToken}`,
      "Content-Type": "application/json",
      Accept: "application/json",
    },
    body: body !== undefined ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(20_000),
  });
  const text = redactEnvSecrets(await res.text());
  let parsed: unknown = text;
  try {
    parsed = JSON.parse(text);
  } catch {
    // keep raw text
  }
  return { status: res.status, ok: res.ok, data: parsed };
}

export async function checkCapabilities(phone: string) {
  const cfg = getRbmConfig();
  const e164 = normalizeE164(phone);
  const path = `/v1/phones/${encodeURIComponent(e164)}/capabilities?requestId=${randomUUID()}&agentId=${encodeURIComponent(cfg.agentId)}`;
  return rbmFetch("GET", path);
}

export async function sendAgentMessage(
  phone: string,
  contentMessage: Record<string, unknown>,
  options?: { messageId?: string; ttl?: string; expireTime?: string }
) {
  const cfg = getRbmConfig();
  const e164 = normalizeE164(phone);
  const id = options?.messageId || randomUUID();
  const path = `/v1/phones/${encodeURIComponent(e164)}/agentMessages?messageId=${encodeURIComponent(id)}&agentId=${encodeURIComponent(cfg.agentId)}`;
  const body: Record<string, unknown> = { contentMessage };
  if (options?.ttl) body.ttl = options.ttl;
  if (options?.expireTime && !options?.ttl) body.expireTime = options.expireTime;
  const res = await rbmFetch("POST", path, body);
  return { messageId: id, phone: e164, ...res };
}

export async function sendAgentEvent(
  phone: string,
  eventType: "IS_TYPING" | "READ",
  messageId?: string
) {
  const cfg = getRbmConfig();
  const e164 = normalizeE164(phone);
  const eventId = randomUUID();
  const path = `/v1/phones/${encodeURIComponent(e164)}/agentEvents?eventId=${eventId}&agentId=${encodeURIComponent(cfg.agentId)}`;
  const body: Record<string, unknown> = { eventType };
  if (eventType === "READ" && messageId) body.messageId = messageId;
  return rbmFetch("POST", path, body);
}

export async function uploadFileByUrl(fileUrl: string, thumbnailUrl?: string) {
  const cfg = getRbmConfig();
  return rbmFetch("POST", "/v1/files", {
    fileUrl,
    ...(thumbnailUrl ? { thumbnailUrl } : {}),
    agentId: cfg.agentId,
  });
}

export function verifyWebhookSignature(
  base64Body: string,
  xGoogSignature: string,
  clientToken: string
): boolean {
  const decoded = Buffer.from(base64Body, "base64");
  const expected = createHmac("sha512", clientToken).update(decoded).digest("base64");
  const a = Buffer.from(expected, "utf8");
  const b = Buffer.from(xGoogSignature.trim(), "utf8");
  if (a.length !== b.length) return false;
  return timingSafeEqual(a, b);
}

export function buildCarouselPayload(input: {
  cardWidth?: "SMALL" | "MEDIUM";
  cards: Array<{
    title: string;
    description?: string;
    mediaUrl?: string;
    mediaHeight?: "SHORT" | "MEDIUM" | "TALL";
    suggestions?: Array<{ label: string; postbackData: string; url?: string }>;
  }>;
}) {
  if (input.cards.length < 2 || input.cards.length > 10) {
    throw new Error("Carousel RBM exige entre 2 e 10 cards.");
  }
  const cardContents = input.cards.map((c) => buildRichCardPayload(c).richCard.standaloneCard.cardContent);
  return {
    richCard: {
      carouselCard: {
        cardWidth: input.cardWidth ?? "MEDIUM",
        cardContents,
      },
    },
  };
}

export async function revokeAgentMessage(phone: string, messageId: string) {
  const cfg = getRbmConfig();
  const e164 = normalizeE164(phone);
  const path = `/v1/phones/${encodeURIComponent(e164)}/agentMessages/${encodeURIComponent(messageId)}?agentId=${encodeURIComponent(cfg.agentId)}`;
  return rbmFetch("DELETE", path);
}

export function buildRichCardPayload(input: {
  title: string;
  description?: string;
  mediaUrl?: string;
  mediaHeight?: "SHORT" | "MEDIUM" | "TALL";
  suggestions?: Array<{ label: string; postbackData: string; url?: string }>;
}) {
  const suggestions = (input.suggestions ?? []).slice(0, 4).map((s) => {
    validateSuggestionText(s.label);
    if (s.url) {
      return {
        action: {
          text: s.label,
          postbackData: s.postbackData,
          openUrlAction: { url: s.url },
        },
      };
    }
    return {
      reply: {
        text: s.label,
        postbackData: s.postbackData,
      },
    };
  });

  return {
    richCard: {
      standaloneCard: {
        cardOrientation: "VERTICAL",
        cardContent: {
          title: input.title.slice(0, 200),
          ...(input.description ? { description: input.description.slice(0, 2000) } : {}),
          ...(input.mediaUrl
            ? {
                media: {
                  height: input.mediaHeight ?? "MEDIUM",
                  contentInfo: { fileUrl: input.mediaUrl, forceRefresh: false },
                },
              }
            : {}),
          ...(suggestions.length ? { suggestions } : {}),
        },
      },
    },
  };
}
