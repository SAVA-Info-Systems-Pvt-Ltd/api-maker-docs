// Opens every connection string of cases.tsv for Java : java -cp 'jars/*' Run.java <cases.tsv> <out.json>
import java.nio.file.*;
import java.sql.*;
import java.util.*;

public class Run {
    static final Map<String, String> ENCRYPTED = Map.of(
        "postgresql", "SELECT ssl::text FROM pg_stat_ssl WHERE pid = pg_backend_pid()", "mysql", "SHOW SESSION STATUS LIKE 'Ssl_cipher'", "mariadb", "SHOW SESSION STATUS LIKE 'Ssl_cipher'",
        "sqlserver", "SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID", "oracle", "SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual");

    static String quote(Object value) {
        return value == null ? "null" : "\"" + value.toString().replace("\\", "\\\\").replace("\"", "\\\"").replace("\n", " ").replace("\t", " ") + "\"";
    }

    static String mongo(String text, String database) {
        try (var client = com.mongodb.client.MongoClients.create(text)) {
            var items = client.getDatabase(database).getCollection("am_items");
            items.deleteMany(new org.bson.Document());
            items.insertOne(new org.bson.Document("_id", 1));
            try {
                items.insertOne(new org.bson.Document("_id", 1));
                return "";
            } catch (com.mongodb.MongoWriteException e) {
                return "\"encrypted\": false, \"error\": {\"getCode()\": " + e.getCode() + "}";
            }
        }
    }

    static String open(String kind, String text, String user, String password, boolean apart, boolean probe) throws SQLException {
        try (Connection db = apart ? DriverManager.getConnection(text, user, password) : DriverManager.getConnection(text); Statement s = db.createStatement()) {
            ResultSet rows = s.executeQuery(ENCRYPTED.get(kind));
            rows.next();
            String said = rows.getString(rows.getMetaData().getColumnCount());
            boolean encrypted = said != null && !Set.of("false", "FALSE", "tcp", "").contains(said);
            String found = "\"version\": " + quote(db.getMetaData().getDriverVersion()) + ", \"encrypted\": " + encrypted;
            if (probe) try {
                s.executeUpdate("INSERT INTO am_items (id) VALUES (1)");
            } catch (SQLException e) {
                found += ", \"error\": {\"getSQLState()\": " + quote(e.getSQLState()) + ", \"getErrorCode()\": " + e.getErrorCode() + "}";
            }
            return found;
        }
    }

    public static void main(String[] args) throws Exception {
        java.util.logging.LogManager.getLogManager().reset();
        List<String> results = new ArrayList<>();
        for (String line : Files.readAllLines(Path.of(args[0]))) {
            String[] c = line.split("\t", -1);          // id, runner, kind, string, tls, user, password, database, how the password is written
            if (!c[1].equals("java")) continue;
            boolean apart = c[8].equals("apart");
            String row = "{\"id\": " + c[0] + ", ";
            try {
                row += (c[2].equals("mongodb") ? mongo(c[3], c[7]) : open(c[2], c[3], c[5], c[6], apart, true)) + ", \"ok\": true";
            } catch (Exception e) {
                row += "\"ok\": false, \"says\": " + quote(e.getMessage());
            }
            if (!c[4].isEmpty()) try {
                row += ", \"tls\": " + open(c[2], c[4], c[5], c[6], apart, false).endsWith("true");
            } catch (Exception e) {
                row += ", \"tls_says\": " + quote(e.getMessage());
            }
            results.add(row + "}");
        }
        Files.writeString(Path.of(args[1]), "[" + String.join(",\n", results) + "]");
    }
}
