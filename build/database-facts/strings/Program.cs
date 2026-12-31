// Opens every connection string of cases.json for .NET : dotnet run <cases.json> <out.json>
using System.Data.Common;
using System.Text.Json;
using MongoDB.Bson;
using MongoDB.Driver;

var encrypted = new Dictionary<string, string> {
    ["postgresql"] = "SELECT ssl::text FROM pg_stat_ssl WHERE pid = pg_backend_pid()", ["mysql"] = "SHOW SESSION STATUS LIKE 'Ssl_cipher'", ["mariadb"] = "SHOW SESSION STATUS LIKE 'Ssl_cipher'",
    ["sqlserver"] = "SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID", ["oracle"] = "SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual",
};

DbConnection Make(string driver, string text) => driver switch {
    "Npgsql" => new Npgsql.NpgsqlConnection(text),
    "MySqlConnector" => new MySqlConnector.MySqlConnection(text),
    "Microsoft.Data.SqlClient" => new Microsoft.Data.SqlClient.SqlConnection(text),
    _ => new Oracle.ManagedDataAccess.Client.OracleConnection(text),
};

Dictionary<string, object?> Code(Exception e) => e switch {
    Npgsql.PostgresException p => new() { ["SqlState"] = p.SqlState },
    MySqlConnector.MySqlException m => new() { ["Number"] = m.Number, ["SqlState"] = m.SqlState },
    Microsoft.Data.SqlClient.SqlException s => new() { ["Number"] = s.Number },
    Oracle.ManagedDataAccess.Client.OracleException o => new() { ["Number"] = o.Number },
    MongoWriteException w => new() { ["WriteError.Code"] = w.WriteError.Code },
    _ => new() { ["text"] = e.Message },
};

string VersionOf(Type type) => type.Assembly.GetName().Version!.ToString(3);

Dictionary<string, object?> Open(string kind, string driver, string text, string database, bool probe) {
    if (kind == "mongodb") {
        var items = new MongoClient(text).GetDatabase(database).GetCollection<BsonDocument>("am_items");
        items.DeleteMany(new BsonDocument());
        items.InsertOne(new BsonDocument("_id", 1));
        var said = new Dictionary<string, object?> { ["version"] = VersionOf(typeof(MongoClient)), ["encrypted"] = false };
        try { items.InsertOne(new BsonDocument("_id", 1)); } catch (Exception e) { said["error"] = Code(e); }
        return said;
    }
    using var db = Make(driver, text);
    db.Open();
    using var ask = db.CreateCommand();
    ask.CommandText = encrypted[kind];
    var found = new Dictionary<string, object?> { ["version"] = VersionOf(db.GetType()) };
    using (var rows = ask.ExecuteReader()) {
        rows.Read();
        found["encrypted"] = rows.GetValue(rows.FieldCount - 1)?.ToString() is not ("false" or "FALSE" or "tcp" or "" or null);
    }
    if (probe) {
        ask.CommandText = "INSERT INTO am_items (id) VALUES (1)";
        try { ask.ExecuteNonQuery(); } catch (Exception e) { found["error"] = Code(e); }
    }
    return found;
}

var results = new List<Dictionary<string, object?>>();
foreach (var c in JsonDocument.Parse(File.ReadAllText(args[0])).RootElement.EnumerateArray()) {
    string Text(string name) => c.GetProperty(name).GetString()!;
    if (Text("runner") != "dotnet") continue;
    var row = new Dictionary<string, object?> { ["id"] = c.GetProperty("id").GetInt32() };
    try {
        foreach (var (name, value) in Open(Text("database_kind"), Text("driver"), Text("string"), Text("database"), true)) row[name] = value;
        row["ok"] = true;
    } catch (Exception e) { row["ok"] = false; row["says"] = e.Message; }
    if (Text("tls") != "") try { row["tls"] = Open(Text("database_kind"), Text("driver"), Text("tls"), Text("database"), false)["encrypted"]; } catch (Exception e) { row["tls_says"] = e.Message + " " + e.InnerException?.Message; }
    results.Add(row);
}
File.WriteAllText(args[1], JsonSerializer.Serialize(results));
