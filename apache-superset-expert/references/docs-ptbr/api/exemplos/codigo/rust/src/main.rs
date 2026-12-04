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
