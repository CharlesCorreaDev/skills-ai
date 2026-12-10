/**
 * Exemplo funcional em JavaScript moderno (ES Module / Proxy Backend ou Edge Worker).
 * Nunca exponha RBM_ACCESS_TOKEN diretamente no navegador do usuário final;
 * chame este helper a partir do seu backend/BFF ou Worker.
 */

async function safeParseJson(res) {
  const text = await res.text();
  try {
    return text ? JSON.parse(text) : {};
  } catch {
    return { raw: text };
  }
}

export async function sendRcsMessage({
  baseUrl = "https://rcsbusinessmessaging.googleapis.com",
  agentId,
  accessToken,
  phone,
  contentMessage,
}) {
  if (!agentId || !accessToken || !phone || !contentMessage) {
    throw new Error("Parâmetros obrigatórios: agentId, accessToken, phone e contentMessage.");
  }

  const encodedPhone = encodeURIComponent(phone);
  const headers = {
    Authorization: `Bearer ${accessToken}`,
    "Content-Type": "application/json",
  };

  const capUrl = `${baseUrl}/v1/phones/${encodedPhone}/capabilities?requestId=${crypto.randomUUID()}&agentId=${encodeURIComponent(agentId)}`;
  const capRes = await fetch(capUrl, { headers, signal: AbortSignal.timeout(20_000) });
  const capData = await safeParseJson(capRes);

  if (!capRes.ok || !capData.rbmEnabled) {
    return {
      sentVia: "sms_fallback_required",
      rbmEnabled: false,
      status: capRes.status,
      capability: capData,
    };
  }

  const msgUrl = `${baseUrl}/v1/phones/${encodedPhone}/agentMessages?messageId=${crypto.randomUUID()}&agentId=${encodeURIComponent(agentId)}`;
  const msgRes = await fetch(msgUrl, {
    method: "POST",
    headers,
    body: JSON.stringify({ contentMessage }),
    signal: AbortSignal.timeout(20_000),
  });

  return {
    sentVia: msgRes.ok ? "rcs" : "error",
    status: msgRes.status,
    data: await safeParseJson(msgRes),
  };
}
