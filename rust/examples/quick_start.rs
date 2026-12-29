use crawlora_fanaticslive::{
    Client, FanaticsliveLeaguesParams, ModelFanaticsliveLeaguesResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.fanaticslive.leagues(Default::default()).await?;
    let data: ModelFanaticsliveLeaguesResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
