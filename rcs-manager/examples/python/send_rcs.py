#!/usr/bin/env python3
"""Exemplo funcional de envio RCS (Google RBM API v1) em Python 3.10+ (stdlib)."""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

AGENT_ID = os.getenv("RBM_AGENT_ID", "")
ACCESS_TOKEN = os.getenv("RBM_ACCESS_TOKEN", "")
PHONE = sys.argv[1] if len(sys.argv) > 1 else "+5551999999999"

if not AGENT_ID or not ACCESS_TOKEN:
    print("Defina RBM_AGENT_ID e RBM_ACCESS_TOKEN no ambiente.", file=sys.stderr)
    sys.exit(1)


def rbm_request(method: str, url: str, body: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {ACCESS_TOKEN}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw) if raw.strip() else {}
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", errors="replace")
        try:
            parsed = json.loads(raw) if raw.strip() else {}
        except json.JSONDecodeError:
            parsed = {"raw": raw}
        return err.code, parsed


encoded_phone = urllib.parse.quote(PHONE, safe="")
cap_url = (
    f"https://rcsbusinessmessaging.googleapis.com/v1/phones/{encoded_phone}/capabilities"
    f"?requestId={uuid.uuid4()}&agentId={urllib.parse.quote(AGENT_ID, safe='')}"
)
status, cap = rbm_request("GET", cap_url)
if status != 200 or not cap.get("rbmEnabled"):
    print(f"Aparelho {PHONE} sem RCS ativo (HTTP {status}). Acionar fallback SMS.")
    sys.exit(0)

msg_url = (
    f"https://rcsbusinessmessaging.googleapis.com/v1/phones/{encoded_phone}/agentMessages"
    f"?messageId={uuid.uuid4()}&agentId={urllib.parse.quote(AGENT_ID, safe='')}"
)
payload = {
    "contentMessage": {
        "richCard": {
            "standaloneCard": {
                "cardOrientation": "VERTICAL",
                "cardContent": {
                    "title": "Fatura disponível",
                    "description": "Pague sua fatura com Pix em 1 clique.",
                    "suggestions": [
                        {
                            "action": {
                                "text": "Pagar agora",
                                "postbackData": "PAY_PIX",
                                "openUrlAction": {"url": "https://pagar.exemplo.com/pix"},
                            }
                        },
                        {
                            "reply": {
                                "text": "Falar com atendente",
                                "postbackData": "HANDOFF_AGENT",
                            }
                        },
                    ],
                },
            }
        }
    }
}

send_status, result = rbm_request("POST", msg_url, payload)
print(f"HTTP {send_status}")
print(json.dumps(result, indent=2, ensure_ascii=False))
sys.exit(0 if 200 <= send_status < 300 else 1)
