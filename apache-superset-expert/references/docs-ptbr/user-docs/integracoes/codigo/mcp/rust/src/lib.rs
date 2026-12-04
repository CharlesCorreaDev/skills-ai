//! Cliente mínimo para o MCP server do Apache Superset:
//! JSON-RPC 2.0 sobre Streamable HTTP, aceitando respostas JSON ou SSE.

use reqwest::header::{HeaderMap, HeaderValue, ACCEPT, AUTHORIZATION, CONTENT_TYPE};
use serde_json::{json, Value};
use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::Mutex;
use std::time::Duration;

pub const PROTOCOL_VERSION: &str = "2025-06-18";

#[derive(Debug, thiserror::Error)]
pub enum McpError {
    #[error("HTTP: {0}")]
    Http(#[from] reqwest::Error),
    #[error("JSON: {0}")]
    Json(#[from] serde_json::Error),
    #[error("HTTP {status}: {body}")]
    Status { status: u16, body: String },
    #[error("JSON-RPC {code}: {message}")]
    Rpc { code: i64, message: String },
    #[error("ferramenta {0} falhou: {1}")]
    Tool(String, String),
    #[error("resposta SSE sem a mensagem esperada")]
    NoMessage,
}

pub struct SupersetMcp {
    url: String,
    http: reqwest::Client,
    session_id: Mutex<Option<String>>,
    next_id: AtomicU64,
}

impl SupersetMcp {
    /// `token`: API key do Superset ou JWT (None = modo dev, sem auth).
    pub fn new(url: &str, token: Option<&str>) -> Result<Self, McpError> {
        let mut h = HeaderMap::new();
        h.insert(CONTENT_TYPE, HeaderValue::from_static("application/json"));
        h.insert(ACCEPT, HeaderValue::from_static("application/json, text/event-stream"));
        if let Some(t) = token {
            let mut v = HeaderValue::from_str(&format!("Bearer {t}")).expect("token inválido");
            v.set_sensitive(true);
            h.insert(AUTHORIZATION, v);
        }
        let http = reqwest::Client::builder()
            .default_headers(h)
            .timeout(Duration::from_secs(60))
            .build()?;
        Ok(Self { url: url.into(), http, session_id: Mutex::new(None), next_id: AtomicU64::new(1) })
    }

    /// Handshake: initialize + notifications/initialized.
    pub async fn initialize(&self) -> Result<Value, McpError> {
        let res = self
            .rpc("initialize", json!({
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "exemplo-rust", "version": "1.0"}
            }))
            .await?;
        self.post(json!({"jsonrpc": "2.0", "method": "notifications/initialized"}), None).await?;
        Ok(res)
    }

    /// Lista todas as ferramentas (segue nextCursor).
    pub async fn list_tools(&self) -> Result<Vec<Value>, McpError> {
        let mut all = Vec::new();
        let mut cursor: Option<String> = None;
        loop {
            let params = match &cursor { Some(c) => json!({"cursor": c}), None => json!({}) };
            let page = self.rpc("tools/list", params).await?;
            if let Some(arr) = page["tools"].as_array() {
                all.extend(arr.iter().cloned());
            }
            match page["nextCursor"].as_str() {
                Some(c) if !c.is_empty() => cursor = Some(c.to_string()),
                _ => return Ok(all),
            }
        }
    }

    /// Chama uma ferramenta; devolve structuredContent ou o texto decodificado como JSON.
    pub async fn call_tool(&self, name: &str, arguments: Value) -> Result<Value, McpError> {
        let res = self.rpc("tools/call", json!({"name": name, "arguments": arguments})).await?;
        let text: String = res["content"]
            .as_array()
            .map(|a| a.iter().filter_map(|c| c["text"].as_str()).collect())
            .unwrap_or_default();
        if res["isError"].as_bool().unwrap_or(false) {
            return Err(McpError::Tool(name.into(), text));
        }
        if !res["structuredContent"].is_null() {
            return Ok(res["structuredContent"].clone());
        }
        Ok(serde_json::from_str(&text).unwrap_or(Value::String(text)))
    }

    async fn rpc(&self, method: &str, params: Value) -> Result<Value, McpError> {
        let id = self.next_id.fetch_add(1, Ordering::SeqCst);
        let msg = json!({"jsonrpc": "2.0", "id": id, "method": method, "params": params});
        let resp = self.post(msg, Some(id)).await?.ok_or(McpError::NoMessage)?;
        if let Some(e) = resp.get("error") {
            return Err(McpError::Rpc {
                code: e["code"].as_i64().unwrap_or(0),
                message: e["message"].as_str().unwrap_or_default().into(),
            });
        }
        Ok(resp["result"].clone())
    }

    async fn post(&self, payload: Value, id: Option<u64>) -> Result<Option<Value>, McpError> {
        let mut req = self.http.post(&self.url).json(&payload);
        if let Some(sid) = self.session_id.lock().unwrap().clone() {
            req = req.header("Mcp-Session-Id", sid);
        }
        let res = req.send().await?;
        let status = res.status();
        if let Some(sid) = res.headers().get("mcp-session-id").and_then(|v| v.to_str().ok()) {
            *self.session_id.lock().unwrap() = Some(sid.to_string());
        }
        let is_sse = res
            .headers()
            .get(CONTENT_TYPE)
            .and_then(|v| v.to_str().ok())
            .is_some_and(|v| v.starts_with("text/event-stream"));
        let body = res.text().await?;
        if status.as_u16() >= 400 {
            return Err(McpError::Status { status: status.as_u16(), body });
        }
        let Some(id) = id else { return Ok(None) }; // notificação
        if is_sse {
            return parse_sse(&body, id).map(Some);
        }
        Ok(Some(serde_json::from_str(&body)?))
    }
}

/// Extrai do corpo SSE a mensagem JSON-RPC com o id esperado.
fn parse_sse(body: &str, id: u64) -> Result<Value, McpError> {
    let mut data: Vec<&str> = Vec::new();
    for line in body.lines().chain(std::iter::once("")) {
        if let Some(rest) = line.strip_prefix("data:") {
            data.push(rest.trim_start());
        } else if line.is_empty() && !data.is_empty() {
            let msg: Value = serde_json::from_str(&data.join("\n"))?;
            data.clear();
            if msg["id"].as_u64() == Some(id) {
                return Ok(msg);
            }
        }
    }
    Err(McpError::NoMessage)
}
