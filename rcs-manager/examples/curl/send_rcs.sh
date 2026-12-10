#!/usr/bin/env bash
set -euo pipefail

# Exemplo funcional de envio RCS (Google RBM API v1) via cURL
# Requer: RBM_AGENT_ID e RBM_ACCESS_TOKEN definidos no ambiente.

: "${RBM_AGENT_ID:?Defina RBM_AGENT_ID}"
: "${RBM_ACCESS_TOKEN:?Defina RBM_ACCESS_TOKEN}"

PHONE="${1:-+5551999999999}"
ENCODED_PHONE="${PHONE//+/%2B}"
REQ_ID="$(cat /proc/sys/kernel/random/uuid 2>/dev/null || uuidgen)"
MSG_ID="$(cat /proc/sys/kernel/random/uuid 2>/dev/null || uuidgen)"

echo "1) Verificando capacidade RCS para ${PHONE}..."
CAP_RESP="$(curl -sS --max-time 20 -G \
  "https://rcsbusinessmessaging.googleapis.com/v1/phones/${ENCODED_PHONE}/capabilities" \
  --data-urlencode "requestId=${REQ_ID}" \
  --data-urlencode "agentId=${RBM_AGENT_ID}" \
  -H "Authorization: Bearer ${RBM_ACCESS_TOKEN}" || true)"

echo "${CAP_RESP}"
if ! echo "${CAP_RESP}" | grep -qE '"rbmEnabled"[[:space:]]*:[[:space:]]*true'; then
  echo "Aparelho ${PHONE} sem suporte RCS. Acionar fallback SMS."
  exit 0
fi

echo "2) Enviando mensagem RCS com Suggested Reply..."
curl -fsS --max-time 20 -X POST -G \
  "https://rcsbusinessmessaging.googleapis.com/v1/phones/${ENCODED_PHONE}/agentMessages" \
  --data-urlencode "messageId=${MSG_ID}" \
  --data-urlencode "agentId=${RBM_AGENT_ID}" \
  -H "Authorization: Bearer ${RBM_ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "contentMessage": {
      "text": "Olá! Sua entrega chegou ao centro de distribuição.",
      "suggestions": [
        { "reply": { "text": "Acompanhar", "postbackData": "TRACK_NOW" } }
      ]
    }
  }'
echo ""
