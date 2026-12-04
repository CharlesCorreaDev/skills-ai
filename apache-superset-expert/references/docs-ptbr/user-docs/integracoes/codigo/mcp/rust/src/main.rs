use serde_json::json;
use superset_mcp::SupersetMcp;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let url = std::env::var("SUPERSET_MCP_URL").unwrap_or_else(|_| "http://localhost:5008/mcp".into());
    let token = std::env::var("SUPERSET_MCP_TOKEN").ok();
    let mcp = SupersetMcp::new(&url, token.as_deref())?;

    let info = mcp.initialize().await?;
    println!("servidor: {}", info["serverInfo"]);

    let tools = mcp.list_tools().await?;
    let names: Vec<&str> = tools.iter().take(10).filter_map(|t| t["name"].as_str()).collect();
    println!("ferramentas: {}", names.join(", "));

    println!("health_check -> {}", mcp.call_tool("health_check", json!({})).await?);

    // Os parâmetros das ferramentas do Superset vão dentro de "request"
    let dash = mcp
        .call_tool("list_dashboards", json!({"request": {"page": 1, "page_size": 5}}))
        .await?;
    for d in dash["dashboards"].as_array().into_iter().flatten() {
        println!("  #{} {}", d["id"], d["dashboard_title"].as_str().unwrap_or(""));
    }

    let sql = mcp
        .call_tool("execute_sql", json!({"request": {"database_id": 1, "sql": "SELECT 1"}}))
        .await?;
    println!("execute_sql -> {}", sql["rows"]);
    Ok(())
}
