// Opens every connection string of cases.json for Go : go run run.go <cases.json> <out.json>
package main

import (
	"context"
	"database/sql"
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"runtime/debug"
	"strings"
	"time"

	"github.com/go-sql-driver/mysql"
	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgconn"
	"github.com/lib/pq"
	mssql "github.com/microsoft/go-mssqldb"
	_ "github.com/sijms/go-ora/v2"
	"github.com/sijms/go-ora/v2/network"
	"go.mongodb.org/mongo-driver/v2/bson"
	"go.mongodb.org/mongo-driver/v2/mongo"
	"go.mongodb.org/mongo-driver/v2/mongo/options"
)

type one struct {
	ID     int    `json:"id"`
	Runner string `json:"runner"`
	Kind   string `json:"database_kind"`
	Driver string `json:"driver"`
	Text   string `json:"string"`
	TLS    string `json:"tls"`
	DB     string `json:"database"`
}

var isEncrypted = map[string]string{
	"postgresql": "SELECT ssl::text FROM pg_stat_ssl WHERE pid = pg_backend_pid()", "mysql": "SELECT VARIABLE_VALUE FROM performance_schema.session_status WHERE VARIABLE_NAME = 'Ssl_cipher'",
	"mariadb": "SELECT VARIABLE_VALUE FROM information_schema.session_status WHERE VARIABLE_NAME = 'SSL_CIPHER'", "sqlserver": "SELECT encrypt_option FROM sys.dm_exec_connections WHERE session_id = @@SPID", "oracle": "SELECT SYS_CONTEXT('USERENV', 'NETWORK_PROTOCOL') FROM dual",
}

const duplicate = "INSERT INTO am_items (id) VALUES (1)"

var modules = map[string]string{"pgx": "github.com/jackc/pgx/v5", "lib/pq": "github.com/lib/pq", "go-sql-driver": "github.com/go-sql-driver/mysql", "go-mssqldb": "github.com/microsoft/go-mssqldb", "go-ora": "github.com/sijms/go-ora/v2", "mongo-driver": "go.mongodb.org/mongo-driver/v2"}

func yes(v string) bool { return v != "" && v != "false" && v != "FALSE" && v != "tcp" }

func codeOf(err error) map[string]any {
	var a *pgconn.PgError
	var b *pq.Error
	var c *mysql.MySQLError
	var d mssql.Error
	var e *network.OracleError
	switch {
	case errors.As(err, &a):
		return map[string]any{"PgError.Code": a.Code}
	case errors.As(err, &b):
		return map[string]any{"pq.Error.Code": string(b.Code)}
	case errors.As(err, &c):
		return map[string]any{"MySQLError.Number": c.Number}
	case errors.As(err, &d):
		return map[string]any{"mssql.Error.Number": d.Number}
	case errors.As(err, &e):
		return map[string]any{"OracleError.ErrCode": e.ErrCode}
	}
	return map[string]any{"text": err.Error()}
}

func open(ctx context.Context, c one, text string, probe bool) (map[string]any, error) {
	out := map[string]any{}
	if c.Driver == "mongo-driver" {
		client, err := mongo.Connect(options.Client().ApplyURI(text))
		if err != nil {
			return nil, err
		}
		defer client.Disconnect(ctx)
		items := client.Database(c.DB).Collection("am_items")
		items.DeleteMany(ctx, bson.M{})
		if _, err = items.InsertOne(ctx, bson.M{"_id": 1}); err != nil {
			return nil, err
		}
		_, err = items.InsertOne(ctx, bson.M{"_id": 1})
		var w mongo.WriteException
		if errors.As(err, &w) {
			out["error"] = map[string]any{"WriteErrors[0].Code": w.WriteErrors[0].Code}
		}
		out["encrypted"] = false
		return out, nil
	}
	var said string
	if c.Driver == "pgx" {
		db, err := pgx.Connect(ctx, text)
		if err != nil {
			return nil, err
		}
		defer db.Close(ctx)
		if err = db.QueryRow(ctx, isEncrypted[c.Kind]).Scan(&said); err != nil {
			return nil, err
		}
		if probe {
			_, err = db.Exec(ctx, duplicate)
			out["error"] = codeOf(err)
		}
	} else {
		db, err := sql.Open(map[string]string{"lib/pq": "postgres", "go-sql-driver": "mysql", "go-mssqldb": "sqlserver", "go-ora": "oracle"}[c.Driver], text)
		if err != nil {
			return nil, err
		}
		defer db.Close()
		if err = db.QueryRowContext(ctx, isEncrypted[c.Kind]).Scan(&said); err != nil {
			return nil, err
		}
		if probe {
			_, err = db.ExecContext(ctx, duplicate)
			out["error"] = codeOf(err)
		}
	}
	out["encrypted"] = yes(said)
	return out, nil
}

func main() {
	raw, _ := os.ReadFile(os.Args[1])
	var cases []one
	if err := json.Unmarshal(raw, &cases); err != nil {
		panic(err)
	}
	info, _ := debug.ReadBuildInfo()
	versions := map[string]string{}
	for _, d := range info.Deps {
		versions[d.Path] = strings.TrimPrefix(d.Version, "v")
	}
	results := []map[string]any{}
	for _, c := range cases {
		if c.Runner != "go" {
			continue
		}
		ctx, cancel := context.WithTimeout(context.Background(), 15*time.Second)
		row, err := open(ctx, c, c.Text, true)
		if err != nil {
			row = map[string]any{"ok": false, "says": err.Error()}
		} else {
			row["ok"] = true
		}
		row["id"], row["version"] = c.ID, versions[modules[c.Driver]]
		if c.TLS != "" {
			if tls, err := open(ctx, c, c.TLS, false); err != nil {
				row["tls_says"] = err.Error()
			} else {
				row["tls"] = tls["encrypted"]
			}
		}
		results = append(results, row)
		cancel()
	}
	text, _ := json.MarshalIndent(results, "", " ")
	if err := os.WriteFile(os.Args[2], text, 0o644); err != nil {
		panic(err)
	}
	fmt.Println(len(results), "strings of Go")
}
