// Cargo.toml dependencies:
// reqwest = { version = "0.12", features = ["json"] }
// tokio = { version = "1", features = ["full"] }
// serde_json = "1"
// uuid = { version = "1", features = ["v4"] }
// urlencoding = "2"
use reqwest::Client;
use serde_json::{json, Value};
use std::{env, process, time::Duration};
use uuid::Uuid;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let agent_id = env::var("RBM_AGENT_ID").expect("Defina RBM_AGENT_ID");
    let token = env::var("RBM_ACCESS_TOKEN").expect("Defina RBM_ACCESS_TOKEN");
    let phone = env::args().nth(1).unwrap_or_else(|| "+5551999999999".to_string());
    let encoded_phone = urlencoding::encode(&phone);
    let encoded_agent = urlencoding::encode(&agent_id);

    let client = Client::builder().timeout(Duration::from_secs(20)).build()?;
    let cap_url = format!(
        "https://rcsbusinessmessaging.googleapis.com/v1/phones/{}/capabilities?requestId={}&agentId={}",
        encoded_phone,
        Uuid::new_v4(),
        encoded_agent
    );

    let cap_res = client.get(&cap_url).bearer_auth(&token).send().await?;
    if !cap_res.status().is_success() {
        println!("Aparelho {} sem RCS ativo (HTTP {}). Acionar fallback SMS.", phone, cap_res.status());
        return Ok(());
    }
    let cap: Value = cap_res.json().await?;
    if !cap["rbmEnabled"].as_bool().unwrap_or(false) {
        println!("Aparelho {} sem RCS ativo. Acionar fallback SMS.", phone);
        return Ok(());
    }

    let msg_url = format!(
        "https://rcsbusinessmessaging.googleapis.com/v1/phones/{}/agentMessages?messageId={}&agentId={}",
        encoded_phone,
        Uuid::new_v4(),
        encoded_agent
    );

    let payload = json!({
        "contentMessage": {
            "text": "Seu código de verificação é 492810.",
            "suggestions": [
                { "reply": { "text": "Não solicitei", "postbackData": "FRAUD_REPORT" } }
            ]
        }
    });

    let res = client
        .post(&msg_url)
        .bearer_auth(&token)
        .json(&payload)
        .send()
        .await?;

    let status = res.status();
    println!("HTTP {}", status);
    println!("{}", res.text().await?);
    if !status.is_success() {
        process::exit(1);
    }
    Ok(())
}
