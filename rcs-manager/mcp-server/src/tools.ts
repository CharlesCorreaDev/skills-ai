import { z } from "zod";
import { requireSendConfirmation, sanitizeText } from "./gate.js";
import {
  buildCarouselPayload,
  buildRichCardPayload,
  checkCapabilities,
  getRbmConfig,
  revokeAgentMessage,
  sendAgentEvent,
  sendAgentMessage,
  uploadFileByUrl,
  verifyWebhookSignature,
} from "./rbm-client.js";

export interface RcsToolSpec {
  name: string;
  category: "status" | "builder" | "messaging" | "billing" | "webhook";
  summary: string;
  mutates: boolean;
  inputSchema: z.ZodTypeAny;
  handler: (input: Record<string, unknown>) => Promise<unknown>;
}

export const RCS_TOOLS: RcsToolSpec[] = [
  {
    name: "rcs_status",
    category: "status",
    summary: "Verifica configuração de RBM_AGENT_ID, RBM_ACCESS_TOKEN e região sem expor segredos.",
    mutates: false,
    inputSchema: z.object({}),
    handler: async () => {
      const cfg = getRbmConfig();
      return {
        region: cfg.region,
        baseUrl: cfg.baseUrl,
        agentIdConfigured: Boolean(cfg.agentId),
        accessTokenConfigured: Boolean(cfg.accessToken),
      };
    },
  },
  {
    name: "rcs_check_capabilities",
    category: "messaging",
    summary: "Consulta se o aparelho suporta RCS (Google RBM v1 capabilities) antes do disparo.",
    mutates: false,
    inputSchema: z.object({ phone: z.string().min(8) }),
    handler: async (input) => checkCapabilities(String(input.phone)),
  },
  {
    name: "rcs_build_rich_card",
    category: "builder",
    summary: "Constrói e valida um payload JSON oficial de Rich Card Standalone (com limites de 25 chars em botões).",
    mutates: false,
    inputSchema: z.object({
      title: z.string().min(1).max(200),
      description: z.string().max(2000).optional(),
      mediaUrl: z.string().url().optional(),
      mediaHeight: z.enum(["SHORT", "MEDIUM", "TALL"]).optional().default("MEDIUM"),
      suggestions: z
        .array(
          z.object({
            label: z.string().min(1).max(25),
            postbackData: z.string().min(1),
            url: z.string().url().optional(),
          })
        )
        .max(4)
        .optional(),
    }),
    handler: async (input) =>
      buildRichCardPayload({
        title: String(input.title),
        description: typeof input.description === "string" ? input.description : undefined,
        mediaUrl: typeof input.mediaUrl === "string" ? input.mediaUrl : undefined,
        mediaHeight: (input.mediaHeight as "SHORT" | "MEDIUM" | "TALL") ?? "MEDIUM",
        suggestions: input.suggestions as Array<{ label: string; postbackData: string; url?: string }> | undefined,
      }),
  },
  {
    name: "rcs_send_message",
    category: "messaging",
    summary: "Envia mensagem RCS via Google RBM API v1 (com suporte opcional a ttl/expireTime). Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      phone: z.string().min(8),
      contentMessage: z.record(z.unknown()),
      messageId: z.string().optional(),
      ttl: z.string().optional().describe("Duração relativa ex: '60s' (mínimo 6s)"),
      expireTime: z.string().optional().describe("Timestamp UTC RFC 3339"),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireSendConfirmation("rcs_send_message", Boolean(input.confirm));
      return sendAgentMessage(
        String(input.phone),
        input.contentMessage as Record<string, unknown>,
        {
          messageId: typeof input.messageId === "string" ? input.messageId : undefined,
          ttl: typeof input.ttl === "string" ? input.ttl : undefined,
          expireTime: typeof input.expireTime === "string" ? input.expireTime : undefined,
        }
      );
    },
  },
  {
    name: "rcs_build_carousel",
    category: "builder",
    summary: "Constrói e valida um payload JSON oficial de Carousel RBM (2 a 10 cards).",
    mutates: false,
    inputSchema: z.object({
      cardWidth: z.enum(["SMALL", "MEDIUM"]).optional().default("MEDIUM"),
      cards: z.array(
        z.object({
          title: z.string().min(1).max(200),
          description: z.string().max(2000).optional(),
          mediaUrl: z.string().url().optional(),
          mediaHeight: z.enum(["SHORT", "MEDIUM", "TALL"]).optional().default("MEDIUM"),
          suggestions: z
            .array(
              z.object({
                label: z.string().min(1).max(25),
                postbackData: z.string().min(1),
                url: z.string().url().optional(),
              })
            )
            .max(4)
            .optional(),
        })
      ).min(2).max(10),
    }),
    handler: async (input) =>
      buildCarouselPayload({
        cardWidth: (input.cardWidth as "SMALL" | "MEDIUM") ?? "MEDIUM",
        cards: input.cards as Array<{
          title: string;
          description?: string;
          mediaUrl?: string;
          mediaHeight?: "SHORT" | "MEDIUM" | "TALL";
          suggestions?: Array<{ label: string; postbackData: string; url?: string }>;
        }>,
      }),
  },
  {
    name: "rcs_send_agent_event",
    category: "messaging",
    summary: "Envia evento de agente IS_TYPING ou READ via Google RBM v1 agentEvents.",
    mutates: true,
    inputSchema: z.object({
      phone: z.string().min(8),
      eventType: z.enum(["IS_TYPING", "READ"]),
      messageId: z.string().optional(),
    }),
    handler: async (input) =>
      sendAgentEvent(
        String(input.phone),
        input.eventType as "IS_TYPING" | "READ",
        typeof input.messageId === "string" ? input.messageId : undefined
      ),
  },
  {
    name: "rcs_upload_file",
    category: "messaging",
    summary: "Pré-carrega mídia por URL no Google RBM (POST /v1/files) para reutilizar em Rich Cards.",
    mutates: true,
    inputSchema: z.object({
      fileUrl: z.string().url(),
      thumbnailUrl: z.string().url().optional(),
    }),
    handler: async (input) =>
      uploadFileByUrl(
        String(input.fileUrl),
        typeof input.thumbnailUrl === "string" ? input.thumbnailUrl : undefined
      ),
  },
  {
    name: "rcs_verify_webhook_signature",
    category: "webhook",
    summary: "Valida assinatura HMAC-SHA512 (X-Goog-Signature) de webhooks recebidos do Google RBM.",
    mutates: false,
    inputSchema: z.object({
      base64Body: z.string().min(1),
      xGoogSignature: z.string().min(1),
      clientToken: z.string().min(1),
    }),
    handler: async (input) => ({
      valid: verifyWebhookSignature(
        String(input.base64Body),
        String(input.xGoogSignature),
        String(input.clientToken)
      ),
    }),
  },
  {
    name: "rcs_revoke_message",
    category: "messaging",
    summary: "Revoga mensagem RCS ainda não entregue pelo messageId. Exige confirm: true.",
    mutates: true,
    inputSchema: z.object({
      phone: z.string().min(8),
      messageId: z.string().min(1),
      confirm: z.boolean().optional(),
    }),
    handler: async (input) => {
      requireSendConfirmation("rcs_revoke_message", Boolean(input.confirm));
      return revokeAgentMessage(String(input.phone), String(input.messageId));
    },
  },
  {
    name: "rcs_estimate_cost",
    category: "billing",
    summary: "Estima custos de campanha RCS (Non-Conversational vs Conversational 24h) incluindo fallback SMS.",
    mutates: false,
    inputSchema: z.object({
      mode: z.enum(["non_conversational", "conversational"]),
      audienceSize: z.number().int().min(1),
      rcsUnitCost: z.number().min(0),
      rcsReachRate: z.number().min(0).max(1).optional().default(0.78),
      smsFallbackUnitCost: z.number().min(0).optional().default(0.06),
    }),
    handler: async (input) => {
      const n = Number(input.audienceSize);
      const rate = Number(input.rcsReachRate ?? 0.78);
      const rcsDelivered = Math.round(n * rate);
      const smsFallback = n - rcsDelivered;
      const totalRcs = Number((rcsDelivered * Number(input.rcsUnitCost)).toFixed(2));
      const totalSms = Number((smsFallback * Number(input.smsFallbackUnitCost ?? 0.06)).toFixed(2));
      return {
        mode: input.mode,
        audienceSize: n,
        rcsDelivered,
        smsFallback,
        estimatedRcsCost: totalRcs,
        estimatedSmsFallbackCost: totalSms,
        estimatedTotal: Number((totalRcs + totalSms).toFixed(2)),
      };
    },
  },
  {
    name: "rcs_parse_webhook",
    category: "webhook",
    summary: "Normaliza e sanitiza um payload JSON recebido do webhook RBM (DELIVERED, READ, userMessage, suggestionResponse).",
    mutates: false,
    inputSchema: z.object({ payload: z.record(z.unknown()) }),
    handler: async (input) => {
      const p = input.payload as Record<string, unknown>;
      const eventType =
        typeof p.eventType === "string"
          ? p.eventType
          : p.suggestionResponse
            ? "SUGGESTION_RESPONSE"
            : p.text
              ? "USER_MESSAGE"
              : "UNKNOWN";
      return {
        eventType,
        senderPhoneNumber: typeof p.senderPhoneNumber === "string" ? sanitizeText(p.senderPhoneNumber) : null,
        messageId: typeof p.messageId === "string" ? sanitizeText(p.messageId) : null,
        text: typeof p.text === "string" ? sanitizeText(p.text) : null,
        suggestionResponse: p.suggestionResponse ?? null,
      };
    },
  },
];

export function searchRcsCatalog(query?: string) {
  const q = (query ?? "").toLowerCase().trim();
  return RCS_TOOLS.filter(
    (t) =>
      !q ||
      t.name.toLowerCase().includes(q) ||
      t.category.toLowerCase().includes(q) ||
      t.summary.toLowerCase().includes(q)
  ).map((t) => ({ name: t.name, category: t.category, mutates: t.mutates, summary: t.summary }));
}

export function describeRcsTool(name: string) {
  const found = RCS_TOOLS.find((t) => t.name === name);
  if (!found) throw new Error(`Ferramenta '${name}' não encontrada.`);
  return { name: found.name, category: found.category, mutates: found.mutates, summary: found.summary };
}
