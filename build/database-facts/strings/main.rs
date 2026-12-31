// Opens every connection string of cases.json for Rust : cargo run -- <cases.json> <out.json>
use serde_json::{Value, json};
use sqlx::{Connection, Row};

const DUPLICATE: &str = "INSERT INTO am_items (id) VALUES (1)";

async fn open(kind: &str, driver: &str, text: &str, probe: bool) -> Result<Value, Box<dyn std::error::Error>> {
    if driver == "tokio-postgres" {
        let (client, connection) = tokio_postgres::connect(text, tokio_postgres::NoTls).await?;
        tokio::spawn(connection);
        let encrypted: bool = client.query_one("SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()", &[]).await?.get(0);
        let code = client.execute(DUPLICATE, &[]).await.err().and_then(|e| e.code().map(|c| c.code().to_owned()));
        return Ok(json!({ "encrypted": encrypted, "error": { "code()": code } }));
    }
    if kind == "mongodb" {
        let client = mongodb::Client::with_uri_str(text).await?;
        let items = client.default_database().ok_or("no database in the URI")?.collection::<mongodb::bson::Document>("am_items");
        items.delete_many(mongodb::bson::doc! {}).await?;
        items.insert_one(mongodb::bson::doc! { "_id": 1 }).await?;
        let error = items.insert_one(mongodb::bson::doc! { "_id": 1 }).await.err().ok_or("no error")?;
        let code = match *error.kind {
            mongodb::error::ErrorKind::Write(mongodb::error::WriteFailure::WriteError(ref e)) => e.code,
            _ => 0,
        };
        return Ok(json!({ "encrypted": false, "error": { "WriteError.code": code } }));
    }
    if kind == "postgresql" {
        let mut db = sqlx::PgConnection::connect(text).await?;
        let encrypted: bool = sqlx::query("SELECT ssl FROM pg_stat_ssl WHERE pid = pg_backend_pid()").fetch_one(&mut db).await?.get(0);
        let code = if probe { sqlx::query(DUPLICATE).execute(&mut db).await.err().and_then(|e| e.as_database_error().and_then(|e| e.code().map(|c| c.to_string()))) } else { None };
        return Ok(json!({ "encrypted": encrypted, "error": { "as_database_error().code()": code } }));
    }
    let mut db = sqlx::MySqlConnection::connect(text).await?;
    let cipher: String = sqlx::query("SHOW SESSION STATUS LIKE 'Ssl_cipher'").fetch_one(&mut db).await?.try_get(1).unwrap_or_default();
    let number = if probe { sqlx::query(DUPLICATE).execute(&mut db).await.err().and_then(|e| e.as_database_error().map(|e| e.downcast_ref::<sqlx::mysql::MySqlDatabaseError>().number())) } else { None };
    Ok(json!({ "encrypted": !cipher.is_empty(), "error": { "MySqlDatabaseError.number()": number } }))
}

fn chain(error: &dyn std::error::Error) -> String {
    let mut text = error.to_string();
    let mut inner = error.source();
    while let Some(e) = inner {
        text = format!("{text} : {e}");
        inner = e.source();
    }
    text
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let args: Vec<String> = std::env::args().collect();
    let lock = std::fs::read_to_string("Cargo.lock")?;
    let version = |name: &str| lock.split("[[package]]").find(|p| p.contains(&format!("name = \"{name}\"\n"))).and_then(|p| p.split("version = \"").nth(1)).and_then(|p| p.split('"').next()).unwrap_or_default().to_owned();
    let mut results = Vec::new();
    for c in serde_json::from_str::<Vec<Value>>(&std::fs::read_to_string(&args[1])?)? {
        let text = |name: &str| c[name].as_str().unwrap_or_default();
        if text("runner") != "rust" {
            continue;
        }
        let mut row = match open(text("database_kind"), text("driver"), text("string"), true).await {
            Ok(mut found) => {
                found["ok"] = json!(true);
                found
            }
            Err(e) => json!({ "ok": false, "says": chain(e.as_ref()) }),
        };
        row["id"] = c["id"].clone();
        row["version"] = json!(version(text("driver")));
        if !text("tls").is_empty() {
            match open(text("database_kind"), text("driver"), text("tls"), false).await {
                Ok(found) => row["tls"] = found["encrypted"].clone(),
                Err(e) => row["tls_says"] = json!(chain(e.as_ref())),
            }
        }
        results.push(row);
    }
    std::fs::write(&args[2], serde_json::to_string_pretty(&results)?)?;
    Ok(())
}
