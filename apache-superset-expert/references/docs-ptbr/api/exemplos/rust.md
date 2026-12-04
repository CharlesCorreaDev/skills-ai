# Conectando à API do Superset com Rust

[← API](../README.md) · Outras linguagens: [Python](python.md) · [PHP](php.md) · [Node.js](nodejs.md) · [Go](go.md)

## Requisitos

- Rust 1.75+ (edição 2021)
- Crates: `reqwest` (com `json`, `cookies`, `rustls-tls`), `tokio`, `serde`, `serde_json`, `thiserror`

```toml
[package]
name = "superset-client"
version = "0.1.0"
edition = "2021"

[dependencies]
reqwest = { version = "0.12", default-features = false, features = ["json", "cookies", "rustls-tls"] }
serde = { version = "1", features = ["derive"] }
serde_json = "1"
thiserror = "1"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

## Estrutura

```
codigo/rust/
├── Cargo.toml
└── src/
    ├── lib.rs    # SupersetClient
    └── main.rs   # demonstração
```

```bash
cd codigo/rust
export SUPERSET_URL=https://superset.suaempresa.com.br SUPERSET_USER=svc SUPERSET_PASSWORD=...
cargo run
```

## O cliente

Arquivo: [`codigo/rust/src/lib.rs`](codigo/rust/src/lib.rs)

- `SupersetClient::connect(Config{..})` faz login (ou usa `api_key`)
- `reqwest::Client` com `cookie_store(true)`; `X-CSRFToken`/`Referer` automáticos em escritas
- Refresh automático em `401`; tokens protegidos por `tokio::sync::Mutex` (pode ser compartilhado via `Arc`)
- `request::<T>()` genérico com desserialização via `serde`

```rust
//! Cliente mínimo para a API REST do Apache Superset (reqwest + tokio).
//!
//! - Login JWT com refresh automático em 401, ou API key
//! - Cookie de sessão + token CSRF automáticos para POST/PUT/DELETE
//! - Paginação com o parâmetro `q` (JSON aceito pelo Flask-AppBuilder)

use reqwest::{Method, StatusCode};
use serde::de::DeserializeOwned;
use serde::Deserialize;
use serde_json::{json, Value};
use tokio::sync::Mutex;

#[derive(Debug, thiserror::Error)]
pub enum SupersetError {
    #[error("HTTP {status}: {body}")]
    Http { status: u16, body: String },
    #[error(transparent)]
    Reqwest(#[from] reqwest::Error),
    #[error(transparent)]
    Json(#[from] serde_json::Error),
}

pub type Result<T> = std::result::Result<T, SupersetError>;

#[derive(Clone, Debug, Default)]
pub struct Config {
    pub base_url: String,
    pub username: String,
    pub password: String,
    /// "db" (padrão) ou "ldap"
    pub provider: Option<String>,
    /// Se preenchido, ignora usuário/senha.
    pub api_key: Option<String>,
}

#[derive(Default)]
struct Tokens {
    access: String,
    refresh: Option<String>,
    csrf: Option<String>,
}

pub struct SupersetClient {
    cfg: Config,
    http: reqwest::Client,
    tokens: Mutex<Tokens>,
}

#[derive(Deserialize)]
struct LoginResp {
    access_token: String,
    refresh_token: Option<String>,
}

#[derive(Deserialize)]
pub struct ListPage {
    pub count: usize,
    pub result: Vec<Value>,
}

impl SupersetClient {
    /// Cria o cliente e faz login (quando não há API key).
    pub async fn connect(mut cfg: Config) -> Result<Self> {
        cfg.base_url = cfg.base_url.trim_end_matches('/').to_string();
        let http = reqwest::Client::builder()
            .cookie_store(true) // guarda o cookie "session"
            .timeout(std::time::Duration::from_secs(60))
            .build()?;
        let client = Self { cfg, http, tokens: Mutex::new(Tokens::default()) };
        match client.cfg.api_key.clone() {
            Some(key) => client.tokens.lock().await.access = key,
            None => client.login().await?,
        }
        Ok(client)
    }

    pub async fn login(&self) -> Result<()> {
        let resp = self
            .http
            .post(format!("{}/api/v1/security/login", self.cfg.base_url))
            .json(&json!({
                "username": self.cfg.username,
                "password": self.cfg.password,
                "provider": self.cfg.provider.as_deref().unwrap_or("db"),
                "refresh": true
            }))
            .send()
            .await?;
        if resp.status() != StatusCode::OK {
            let status = resp.status().as_u16();
            return Err(SupersetError::Http { status, body: resp.text().await? });
        }
        let data: LoginResp = resp.json().await?;
        let mut t = self.tokens.lock().await;
        t.access = data.access_token;
        t.refresh = data.refresh_token;
        t.csrf = None;
        Ok(())
    }

    async fn refresh(&self) -> Result<()> {
        let refresh = self.tokens.lock().await.refresh.clone();
        if let Some(rt) = refresh {
            let resp = self
                .http
                .post(format!("{}/api/v1/security/refresh", self.cfg.base_url))
                .bearer_auth(rt)
                .send()
                .await?;
            if resp.status() == StatusCode::OK {
                let v: Value = resp.json().await?;
                let mut t = self.tokens.lock().await;
                t.access = v["access_token"].as_str().unwrap_or_default().to_string();
                t.csrf = None;
                return Ok(());
            }
        }
        self.login().await
    }

    async fn ensure_csrf(&self) -> Result<String> {
        if let Some(c) = self.tokens.lock().await.csrf.clone() {
            return Ok(c);
        }
        let v: Value = self.request(Method::GET, "/api/v1/security/csrf_token/", &[], None).await?;
        let csrf = v["result"].as_str().unwrap_or_default().to_string();
        self.tokens.lock().await.csrf = Some(csrf.clone());
        Ok(csrf)
    }

    async fn send_raw(
        &self,
        method: Method,
        path: &str,
        params: &[(&str, String)],
        body: Option<&Value>,
    ) -> Result<reqwest::Response> {
        let mut retried = false;
        loop {
            let access = self.tokens.lock().await.access.clone();
            let mut req = self
                .http
                .request(method.clone(), format!("{}{}", self.cfg.base_url, path))
                .bearer_auth(&access)
                .header("Accept", "application/json")
                .query(params);
            if matches!(method, Method::POST | Method::PUT | Method::PATCH | Method::DELETE) {
                let csrf = Box::pin(self.ensure_csrf()).await?;
                req = req.header("X-CSRFToken", csrf).header("Referer", &self.cfg.base_url);
            }
            if let Some(b) = body {
                req = req.json(b);
            }
            let resp = req.send().await?;
            if resp.status() == StatusCode::UNAUTHORIZED && !retried && self.cfg.api_key.is_none() {
                retried = true;
                Box::pin(self.refresh()).await?;
                continue;
            }
            if resp.status().as_u16() >= 400 {
                let status = resp.status().as_u16();
                return Err(SupersetError::Http { status, body: resp.text().await? });
            }
            return Ok(resp);
        }
    }

    /// Requisição genérica que desserializa o JSON da resposta.
    pub async fn request<T: DeserializeOwned>(
        &self,
        method: Method,
        path: &str,
        params: &[(&str, String)],
        body: Option<Value>,
    ) -> Result<T> {
        let resp = self.send_raw(method, path, params, body.as_ref()).await?;
        Ok(resp.json().await?)
    }

    /// Serializa o parâmetro `q` (JSON é aceito; Rison equivalente: `(page:0,...)`).
    pub fn q(v: &Value) -> String {
        v.to_string()
    }

    /// Percorre todas as páginas de GET /api/v1/{resource}/.
    pub async fn list_all(&self, resource: &str, filters: Value, page_size: usize) -> Result<Vec<Value>> {
        let mut all = Vec::new();
        let mut page = 0;
        loop {
            let mut q = json!({ "page": page, "page_size": page_size });
            if filters.as_array().map_or(false, |a| !a.is_empty()) {
                q["filters"] = filters.clone();
            }
            let p: ListPage = self
                .request(Method::GET, &format!("/api/v1/{resource}/"), &[("q", Self::q(&q))], None)
                .await?;
            let count = p.count;
            all.extend(p.result);
            if (page + 1) * page_size >= count {
                return Ok(all);
            }
            page += 1;
        }
    }

    pub async fn chart_data(&self, chart_id: u64) -> Result<Value> {
        self.request(Method::GET, &format!("/api/v1/chart/{chart_id}/data/"), &[("format", "json".into())], None)
            .await
    }

    pub async fn execute_sql(&self, database_id: u64, sql: &str, schema: Option<&str>) -> Result<Value> {
        let mut body = json!({ "database_id": database_id, "sql": sql, "runAsync": false, "queryLimit": 1000 });
        if let Some(s) = schema {
            body["schema"] = json!(s);
        }
        self.request(Method::POST, "/api/v1/sqllab/execute/", &[], Some(body)).await
    }

    pub async fn guest_token(&self, embedded_uuid: &str, rls_clause: Option<&str>) -> Result<String> {
        let rls: Vec<Value> = rls_clause.map(|c| json!({ "clause": c })).into_iter().collect();
        let body = json!({
            "user": { "username": "convidado", "first_name": "Convidado", "last_name": "Embed" },
            "resources": [ { "type": "dashboard", "id": embedded_uuid } ],
            "rls": rls
        });
        let v: Value = self.request(Method::POST, "/api/v1/security/guest_token/", &[], Some(body)).await?;
        Ok(v["token"].as_str().unwrap_or_default().to_string())
    }

    /// Retorna os bytes do ZIP de exportação.
    pub async fn export_dashboards(&self, ids: &[u64]) -> Result<Vec<u8>> {
        let resp = self
            .send_raw(Method::GET, "/api/v1/dashboard/export/", &[("q", Self::q(&json!(ids)))], None)
            .await?;
        Ok(resp.bytes().await?.to_vec())
    }
}
```

## Programa de exemplo

Arquivo: [`codigo/rust/src/main.rs`](codigo/rust/src/main.rs)

```rust
use serde_json::json;
use superset_client::{Config, SupersetClient};

fn env(k: &str, def: &str) -> String {
    std::env::var(k).ok().filter(|v| !v.is_empty()).unwrap_or_else(|| def.to_string())
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = SupersetClient::connect(Config {
        base_url: env("SUPERSET_URL", "http://localhost:8088"),
        username: env("SUPERSET_USER", "admin"),
        password: env("SUPERSET_PASSWORD", "admin"),
        provider: None,
        api_key: std::env::var("SUPERSET_API_KEY").ok().filter(|v| !v.is_empty()),
    })
    .await?;

    println!("== Dashboards com 'vendas' no título ==");
    let filters = json!([{ "col": "dashboard_title", "opr": "ct", "value": "vendas" }]);
    for d in client.list_all("dashboard", filters, 2).await? {
        println!("  #{}: {}", d["id"], d["dashboard_title"].as_str().unwrap_or(""));
    }

    println!("== Dados do gráfico 1 ==");
    let data = client.chart_data(1).await?;
    println!("  {}", data["result"][0]["data"]);

    println!("== SQL Lab ==");
    let res = client.execute_sql(1, "SELECT 1 AS ok", None).await?;
    println!("  {}", res["data"]);

    println!("== Guest token ==");
    let tok = client
        .guest_token("00000000-0000-0000-0000-000000000000", Some("cliente_id = 123"))
        .await?;
    println!("  {tok}");
    Ok(())
}
```

## Mais exemplos

```rust
use reqwest::Method;
use serde::Deserialize;
use serde_json::json;

// Desserializar direto para structs
#[derive(Deserialize, Debug)]
struct Chart { id: u64, slice_name: String, viz_type: Option<String> }
#[derive(Deserialize)]
struct Page<T> { count: usize, result: Vec<T> }

let q = SupersetClient::q(&json!({ "page": 0, "page_size": 50 }));
let p: Page<Chart> = client.request(Method::GET, "/api/v1/chart/", &[("q", q)], None).await?;
println!("{} gráficos; primeiro: {:?}", p.count, p.result.first());

// PUT
let _: serde_json::Value = client
    .request(Method::PUT, "/api/v1/chart/123", &[], Some(json!({ "slice_name": "Vendas por UF" })))
    .await?;

// Exportar dashboards
let zip = client.export_dashboards(&[1, 2, 3]).await?;
std::fs::write("dashboards.zip", zip)?;

// Tratamento de erro
match client.chart_data(999_999).await {
    Err(superset_client::SupersetError::Http { status: 404, .. }) => println!("não existe"),
    Err(e) => return Err(e.into()),
    Ok(v) => println!("{v}"),
}
```

### Compartilhando entre tarefas (ex.: Axum)

```rust
use std::sync::Arc;
let client = Arc::new(SupersetClient::connect(cfg).await?);

// em um handler Axum:
async fn guest_token(State(sc): State<Arc<SupersetClient>>) -> Json<serde_json::Value> {
    let tok = sc.guest_token("UUID-DO-EMBEDDED", Some("cliente_id = 123")).await.unwrap();
    Json(json!({ "token": tok }))
}
```

Referência completa: [../referencia/README.md](../referencia/README.md).
