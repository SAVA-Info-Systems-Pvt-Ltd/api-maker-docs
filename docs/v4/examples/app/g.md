---
title: "Recipes for Your App: g.sys of API Maker from Node.js, Python, PHP, C#, Go, Rust, Java and Kotlin"
description: "Working examples of g in your own app, in eight languages : paged reads with a total, one row and a count, writes, a big table streamed to a file, a nightly job behind a lock, a rate limit per user, live events to browsers, SQL reports, secrets, the cache, other APIs with retries, errors."
keywords: api maker examples, g.sys examples, getAllGen, getByIdGen, countGen, queryByStreamGen, getLock, rateLimit, emitEventWS, executeQuery, setKey, callExternalApi, export csv stream, nightly job lock, node.js, typescript, python, fastapi, php, csharp, go, rust, java, kotlin, api maker
---

# Recipes for your app

Each recipe is code of your app, on a server : `g` of the client, the calls of the code of API Maker ([`g` in your app](/v4/docs/supabase/g.html) says how it finds the engine). The calls are the ones of [the other pages of this section](/v4/examples/index.html), with the same arguments. Pick your language in the tabs : every recipe of the page shows it from then on.

Every recipe starts with the same lines :

=== "TypeScript"

    ```typescript linenums="1"
    import { createG } from '{{ am.client_js }}/g'

    const g = createG()                                   // one for the app : nothing is reached before the first call
    const notes = { instance: 'supabase', database: 'postgres', collection: 'public.notes' }
    ```

=== "Python"

    ```python linenums="1"
    import csv
    import json

    from api_maker_client.g import Errors, create_g

    g = create_g()  # one for the app : nothing is reached before the first call
    ```

=== "PHP"

    ```php linenums="1"
    <?php
    require __DIR__ . '/vendor/autoload.php';

    use ApiMaker\Am\AmErrors;
    use ApiMaker\G;

    $g = G::create(); // one for the app : nothing is reached before the first call
    ```

    The functions of the recipes take `$g` as their first argument.

=== "C#"

    ```csharp linenums="1"
    using System.Text.Json.Nodes;
    using ApiMaker;
    using ApiMaker.Am;

    public static class Notes
    {
        static readonly ApiMakerG g = ApiMakerG.Create(); // one for the app : nothing is reached before the first call

        // the methods of the recipes
    }
    ```

=== "Go"

    ```go linenums="1"
    import (
    	"encoding/csv"
    	"encoding/json"
    	"errors"
    	"fmt"
    	"os"

    	apimaker "{{ am.client_go }}"
    	"{{ am.client_go }}/am"
    )

    // One for the app, safe for goroutines : nothing is reached before the first call.
    var g = apimaker.NewG(apimaker.GOptions{})
    ```

=== "Rust"

    ```rust linenums="1"
    use std::fs::File;
    use std::io::Write;

    use api_maker_client::am::{
        self, CallExternalApi, Count, ExecuteQuery, GetAll, GetById, GetLock, Query, RemoveById, RemoveByQuery,
        Save, UpdateById, UpdateMany, Value, json,
    };
    use api_maker_client::{G, GOptions};

    fn main() -> Result<(), am::Errors> {
        let g = G::new(GOptions::default()); // one for the app (Send and Sync) : nothing is reached before the first call
        nightly(&g)?;                        // a recipe
        Ok(())
    }
    ```

    The functions of the recipes take `&G`. A call blocks its thread until it is answered : in async code, call them in `tokio::task::spawn_blocking`.

=== "Java"

    ```java linenums="1"
    import dev.apimaker.ApiMakerG;
    import dev.apimaker.am.*;

    import java.io.PrintWriter;
    import java.util.List;
    import java.util.Map;

    public class Notes {
        static final ApiMakerG g = ApiMakerG.create(); // one for the app : nothing is reached before the first call

        // the methods of the recipes
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    import dev.apimaker.ApiMakerG
    import dev.apimaker.am.*
    import java.io.File

    val g = ApiMakerG.create() // one for the app : nothing is reached before the first call
    ```

`public.notes` is a table of the project, made by a migration :

```sql
create table public.notes (
    id bigint generated always as identity primary key,
    text text not null,
    done boolean not null default false,
    created_at timestamptz not null default now()
);
```

A table made by a migration has no schema of API Maker : its calls are the ones of `g.sys.db.gen` (`getAllGen`…). In TypeScript a date of a row is a `Date` ; in the other languages it is its text, as their custom APIs get it.

## A page of rows, and how many there are { #page }

=== "TypeScript"

    ```typescript linenums="1"
    async function page(number: number, size = 20) {
        const answer = await g.sys.db.gen.getAllGen(
            { ...notes, queryParams: { find: { done: false }, sort: '-created_at', skip: number * size, limit: size, getTotalCount: true } },
            true,   // the whole answer : its rows in data, the count beside them
        )
        return { rows: answer.data, total: answer.totalCount }
    }
    ```

=== "Python"

    ```python linenums="1"
    def page(number, size=20):
        answer = g.sys.db.gen.full.get_all_gen(  # full : the whole answer, its rows in data, the count beside them
            "supabase", "postgres", "public.notes",
            find={"done": False}, sort="-created_at", skip=number * size, limit=size, get_total_count=True,
        )
        return {"rows": answer.data, "total": answer.total_count}
    ```

=== "PHP"

    ```php linenums="1"
    function page(G $g, int $number, int $size = 20): array
    {
        $answer = $g->sys->db->gen->full->getAllGen( // full : the whole answer, its rows in data, the count beside them
            'supabase', 'postgres', 'public.notes',
            find: ['done' => false], sort: '-created_at', skip: $number * $size, limit: $size, getTotalCount: true,
        );
        return ['rows' => $answer->data, 'total' => $answer->totalCount];
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task<(List<JsonObject> Rows, long Total)> Page(int number, int size = 20)
    {
        // Full : the whole answer, its rows in Data, the count beside them
        var answer = await g.Sys.Db.Gen.Full.GetAllGen(new GetAll("supabase", "postgres", "public.notes")
        {
            Find = new JsonObject { ["done"] = false }, Sort = "-created_at", Skip = number * size, Limit = size, GetTotalCount = true,
        });
        return (answer.Data, answer.TotalCount);
    }
    ```

=== "Go"

    ```go linenums="1"
    func page(number, size int) ([]am.M, int, error) {
    	// Full : the whole answer, its rows in Data, the count beside them
    	answer, err := g.Sys.Db.Gen.Full.GetAllGen(am.GetAll{
    		Instance: "supabase", Database: "postgres", Collection: "public.notes",
    		Find: am.M{"done": false}, Sort: "-created_at", Skip: number * size, Limit: size, GetTotalCount: true,
    	})
    	if err != nil {
    		return nil, 0, err
    	}
    	return answer.Data, answer.TotalCount, nil
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn page(g: &G, number: i64, size: i64) -> Result<(Vec<Value>, Option<i64>), am::Errors> {
        // full : the whole answer, its rows in data, the count beside them
        let answer = g.sys.db.full.get_all_gen(
            GetAll::new("supabase", "postgres", "public.notes")
                .find(json!({ "done": false })).sort("-created_at").skip(number * size).limit(size).get_total_count(true),
        )?;
        Ok((answer.data, answer.total_count))
    }
    ```

=== "Java"

    ```java linenums="1"
    static ApiResponse<List<JsonObject>> page(int number, int size) {
        // full : the whole answer, its rows in getData(), the count in getTotalCount()
        return g.sys.db.gen.full.getAllGen(
            new GetAll("supabase", "postgres", "public.notes")
                .find(Map.of("done", false)).sort("-created_at").skip(number * size).limit(size).getTotalCount(true));
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun page(number: Int, size: Int = 20): Pair<List<JsonObject>, Long> {
        // full : the whole answer, its rows in data, the count beside them
        val answer = g.sys.db.gen.full.getAllGen(
            GetAll("supabase", "postgres", "public.notes")
                .find(mapOf("done" to false)).sort("-created_at").skip((number * size).toLong()).limit(size.toLong()).getTotalCount(true),
        )
        return answer.data to answer.totalCount
    }
    ```

`find` takes MongoDB's operators on every database : `{ created_at: { $gte: '2026-12-01' } }`, `{ text: { $regex: 'invoice' } }`, `{ $or: [...] }`.

## One row, and a count { #one }

A call by id names the primary key of the table (`primaryKey`) : a table made by a migration has no schema of API Maker to say it.

=== "TypeScript"

    ```typescript linenums="1"
    async function one(id: number) {
        const note = await g.sys.db.gen.getByIdGen({ ...notes, primaryKey: 'id', id })   // null when there is none
        const open = await g.sys.db.gen.countGen({ ...notes, find: { done: false } })
        return { note, open }
    }
    ```

=== "Python"

    ```python linenums="1"
    def one(id):
        note = g.sys.db.gen.get_by_id_gen("supabase", "postgres", "public.notes", id, primary_key="id")  # None when there is none
        open_notes = g.sys.db.gen.count_gen("supabase", "postgres", "public.notes", find={"done": False})
        return note, open_notes
    ```

=== "PHP"

    ```php linenums="1"
    function one(G $g, int $id): array
    {
        $note = $g->sys->db->gen->getByIdGen('supabase', 'postgres', 'public.notes', $id, primaryKey: 'id'); // null when there is none
        $open = $g->sys->db->gen->countGen('supabase', 'postgres', 'public.notes', find: ['done' => false]);
        return [$note, $open];
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task<(JsonObject? Note, long Open)> One(long id)
    {
        var note = await g.Sys.Db.Gen.GetByIdGen(new GetById("supabase", "postgres", "public.notes", id) { PrimaryKey = "id" }); // null when there is none
        var open = await g.Sys.Db.Gen.CountGen(new Count("supabase", "postgres", "public.notes") { Find = new JsonObject { ["done"] = false } });
        return (note, open);
    }
    ```

=== "Go"

    ```go linenums="1"
    func one(id int64) (am.M, int, error) {
    	note, err := g.Sys.Db.Gen.GetByIdGen(am.GetById{Instance: "supabase", Database: "postgres", Collection: "public.notes", PrimaryKey: "id", Id: id}) // nil when there is none
    	if err != nil {
    		return nil, 0, err
    	}
    	open, err := g.Sys.Db.Gen.CountGen(am.Count{Instance: "supabase", Database: "postgres", Collection: "public.notes", Find: am.M{"done": false}})
    	return note, open, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn one(g: &G, id: i64) -> Result<(Option<Value>, i64), am::Errors> {
        let note = g.sys.db.get_by_id_gen(GetById::new("supabase", "postgres", "public.notes", id).primary_key("id"))?; // None when there is none
        let open = g.sys.db.count_gen(Count::new("supabase", "postgres", "public.notes").find(json!({ "done": false })))?;
        Ok((note, open))
    }
    ```

=== "Java"

    ```java linenums="1"
    static void one(long id) {
        JsonObject note = g.sys.db.gen.getByIdGen(new GetById("supabase", "postgres", "public.notes", id).primaryKey("id")); // null when there is none
        long open = g.sys.db.gen.countGen(new Count("supabase", "postgres", "public.notes").find(Map.of("done", false)));
        System.out.println(note + " " + open);
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun one(id: Long): Pair<JsonObject?, Long> {
        val note: JsonObject? = g.sys.db.gen.getByIdGen(GetById("supabase", "postgres", "public.notes", id).primaryKey("id")) // null when there is none
        val open = g.sys.db.gen.countGen(Count("supabase", "postgres", "public.notes").find(mapOf("done" to false)))
        return note to open
    }
    ```

## Write, change, remove { #write }

=== "TypeScript"

    ```typescript linenums="1"
    const [saved] = [await g.sys.db.gen.saveSingleOrMultipleGen({ ...notes, saveData: { text: 'Call the bank' } })].flat()
    await g.sys.db.gen.saveSingleOrMultipleGen({ ...notes, saveData: [{ text: 'One', done: false }, { text: 'Two', done: false }] })
    await g.sys.db.gen.updateByIdGen({ ...notes, primaryKey: 'id', id: saved.id, updateData: { done: true } })
    await g.sys.db.gen.updateManyGen({ ...notes, find: { done: true }, updateData: { text: 'Done' } })
    await g.sys.db.gen.removeByIdGen({ ...notes, primaryKey: 'id', id: saved.id })
    await g.sys.db.gen.removeByQueryGen({ ...notes, find: { done: true } })
    ```

=== "Python"

    ```python linenums="1"
    db = g.sys.db.gen
    saved = db.save_single_or_multiple_gen("supabase", "postgres", "public.notes", {"text": "Call the bank"}).row
    db.save_single_or_multiple_gen("supabase", "postgres", "public.notes", [{"text": "One", "done": False}, {"text": "Two", "done": False}])
    db.update_by_id_gen("supabase", "postgres", "public.notes", saved.id, update_data={"done": True}, primary_key="id")
    db.update_many_gen("supabase", "postgres", "public.notes", find={"done": True}, update_data={"text": "Done"})
    db.remove_by_id_gen("supabase", "postgres", "public.notes", saved.id, primary_key="id")
    db.remove_by_query_gen("supabase", "postgres", "public.notes", find={"done": True})
    ```

=== "PHP"

    ```php linenums="1"
    $db = $g->sys->db->gen;
    $saved = $db->saveSingleOrMultipleGen('supabase', 'postgres', 'public.notes', ['text' => 'Call the bank'])->row();
    $db->saveSingleOrMultipleGen('supabase', 'postgres', 'public.notes', [
        ['text' => 'One', 'done' => false],
        ['text' => 'Two', 'done' => false],
    ]);
    $db->updateByIdGen('supabase', 'postgres', 'public.notes', $saved->id, updateData: ['done' => true], primaryKey: 'id');
    $db->updateManyGen('supabase', 'postgres', 'public.notes', find: ['done' => true], updateData: ['text' => 'Done']);
    $db->removeByIdGen('supabase', 'postgres', 'public.notes', $saved->id, primaryKey: 'id');
    $db->removeByQueryGen('supabase', 'postgres', 'public.notes', find: ['done' => true]);
    ```

=== "C#"

    ```csharp linenums="1"
    var db = g.Sys.Db.Gen;
    var saved = await db.SaveSingleOrMultipleGen(new Save("supabase", "postgres", "public.notes", new JsonObject { ["text"] = "Call the bank" }));
    var id = (long)saved.Row!["id"]!;
    await db.SaveSingleOrMultipleGen(new Save("supabase", "postgres", "public.notes", new JsonArray
    {
        new JsonObject { ["text"] = "One", ["done"] = false },
        new JsonObject { ["text"] = "Two", ["done"] = false },
    }));
    await db.UpdateByIdGen(new UpdateById("supabase", "postgres", "public.notes", id) { PrimaryKey = "id", UpdateData = new JsonObject { ["done"] = true } });
    await db.UpdateManyGen(new UpdateMany("supabase", "postgres", "public.notes") { Find = new JsonObject { ["done"] = true }, UpdateData = new JsonObject { ["text"] = "Done" } });
    await db.RemoveByIdGen(new RemoveById("supabase", "postgres", "public.notes", id) { PrimaryKey = "id" });
    await db.RemoveByQueryGen(new RemoveByQuery("supabase", "postgres", "public.notes") { Find = new JsonObject { ["done"] = true } });
    ```

=== "Go"

    ```go linenums="1"
    db := g.Sys.Db.Gen
    saved, err := db.SaveSingleOrMultipleGen(am.Save{Instance: "supabase", Database: "postgres", Collection: "public.notes", SaveData: am.M{"text": "Call the bank"}})
    if err != nil {
    	return err
    }
    id := saved.Row.Int("id")
    if _, err := db.SaveSingleOrMultipleGen(am.Save{Instance: "supabase", Database: "postgres", Collection: "public.notes", SaveData: []any{am.M{"text": "One", "done": false}, am.M{"text": "Two", "done": false}}}); err != nil {
    	return err
    }
    if _, err := db.UpdateByIdGen(am.UpdateById{Instance: "supabase", Database: "postgres", Collection: "public.notes", PrimaryKey: "id", Id: id, UpdateData: am.M{"done": true}}); err != nil {
    	return err
    }
    if _, err := db.UpdateManyGen(am.UpdateMany{Instance: "supabase", Database: "postgres", Collection: "public.notes", Find: am.M{"done": true}, UpdateData: am.M{"text": "Done"}}); err != nil {
    	return err
    }
    if _, err := db.RemoveByIdGen(am.RemoveById{Instance: "supabase", Database: "postgres", Collection: "public.notes", PrimaryKey: "id", Id: id}); err != nil {
    	return err
    }
    _, err = db.RemoveByQueryGen(am.RemoveByQuery{Instance: "supabase", Database: "postgres", Collection: "public.notes", Find: am.M{"done": true}})
    return err
    ```

=== "Rust"

    ```rust linenums="1"
    let saved = g.sys.db.save_single_or_multiple_gen(Save::new("supabase", "postgres", "public.notes", json!({ "text": "Call the bank" })))?;
    let id = saved.row().map(|row| row["id"].clone()).unwrap_or_default();
    g.sys.db.save_single_or_multiple_gen(Save::new("supabase", "postgres", "public.notes", json!([{ "text": "One", "done": false }, { "text": "Two", "done": false }])))?;
    g.sys.db.update_by_id_gen(UpdateById::new("supabase", "postgres", "public.notes", id.clone()).primary_key("id").update_data(json!({ "done": true })))?;
    g.sys.db.update_many_gen(UpdateMany::new("supabase", "postgres", "public.notes").find(json!({ "done": true })).update_data(json!({ "text": "Done" })))?;
    g.sys.db.remove_by_id_gen(RemoveById::new("supabase", "postgres", "public.notes", id).primary_key("id"))?;
    g.sys.db.remove_by_query_gen(RemoveByQuery::new("supabase", "postgres", "public.notes").find(json!({ "done": true })))?;
    ```

=== "Java"

    ```java linenums="1"
    var db = g.sys.db.gen;
    Saved saved = db.saveSingleOrMultipleGen(new Save("supabase", "postgres", "public.notes", Map.of("text", "Call the bank")));
    long id = saved.row().getLong("id");
    db.saveSingleOrMultipleGen(new Save("supabase", "postgres", "public.notes", List.of(
        Map.of("text", "One", "done", false),
        Map.of("text", "Two", "done", false))));
    db.updateByIdGen(new UpdateById("supabase", "postgres", "public.notes", id).primaryKey("id").updateData(Map.of("done", true)));
    db.updateManyGen(new UpdateMany("supabase", "postgres", "public.notes").find(Map.of("done", true)).updateData(Map.of("text", "Done")));
    db.removeByIdGen(new RemoveById("supabase", "postgres", "public.notes", id).primaryKey("id"));
    db.removeByQueryGen(new RemoveByQuery("supabase", "postgres", "public.notes").find(Map.of("done", true)));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val db = g.sys.db.gen
    val saved = db.saveSingleOrMultipleGen(Save("supabase", "postgres", "public.notes", mapOf("text" to "Call the bank")))
    val id = saved.row().getLong("id")
    db.saveSingleOrMultipleGen(Save("supabase", "postgres", "public.notes", listOf(
        mapOf("text" to "One", "done" to false),
        mapOf("text" to "Two", "done" to false),
    )))
    db.updateByIdGen(UpdateById("supabase", "postgres", "public.notes", id).primaryKey("id").updateData(mapOf("done" to true)))
    db.updateManyGen(UpdateMany("supabase", "postgres", "public.notes").find(mapOf("done" to true)).updateData(mapOf("text" to "Done")))
    db.removeByIdGen(RemoveById("supabase", "postgres", "public.notes", id).primaryKey("id"))
    db.removeByQueryGen(RemoveByQuery("supabase", "postgres", "public.notes").find(mapOf("done" to true)))
    ```

A save of several rows is one statement : give every row the same columns. The rows come back as saved, with their ids and defaults. PostgreSQL answers a list even for one row, MongoDB the row : `[…].flat()` reads both in TypeScript, `row` in the typed languages. A table made by a migration has no schema of API Maker : a call by id names its primary key (`primaryKey`).

## A big table to a file { #export }

The rows arrive in bunches of a thousand, as your function takes them : a table of millions of rows goes out with the memory of one bunch.

=== "TypeScript"

    ```typescript linenums="1"
    import { createWriteStream } from 'node:fs'
    import { once } from 'node:events'

    const file = createWriteStream('notes.csv')
    file.write('id,text,done,created_at\n')
    await g.sys.db.gen.queryByStreamGen({ ...notes, sort: 'id' }, async note => {
        const line = `${note.id},"${note.text.replaceAll('"', '""')}",${note.done},${note.created_at.toISOString()}\n`
        if (!file.write(line)) await once(file, 'drain')   // the next row waits for the disk
    })
    file.end()
    ```

=== "Python"

    ```python linenums="1"
    def export():
        with open("notes.csv", "w", newline="") as file:
            lines = csv.writer(file)
            lines.writerow(["id", "text", "done", "created_at"])
            g.sys.db.gen.query_by_stream_gen(
                {"instance": "supabase", "database": "postgres", "collection": "public.notes", "sort": "id"},
                lambda note: lines.writerow([note.id, note.text, note.done, note.created_at]),  # a date is its text
            )
    ```

=== "PHP"

    ```php linenums="1"
    function export(G $g): void
    {
        $file = fopen('notes.csv', 'w');
        fputcsv($file, ['id', 'text', 'done', 'created_at'], escape: '');
        $g->sys->db->gen->queryByStreamGen(
            ['instance' => 'supabase', 'database' => 'postgres', 'collection' => 'public.notes', 'sort' => 'id'],
            function ($note) use ($file) {
                fputcsv($file, [$note->id, $note->text, $note->done ? 'true' : 'false', $note->created_at], escape: ''); // a date is its text
            },
        );
        fclose($file);
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task Export()
    {
        await using var file = new StreamWriter("notes.csv");
        await file.WriteLineAsync("id,text,done,created_at");
        await g.Sys.Db.Gen.QueryByStreamGen(new Query("supabase", "postgres", "public.notes") { Sort = "id" }, async note =>
        {
            var text = ((string?)note["text"] ?? "").Replace("\"", "\"\"");
            await file.WriteLineAsync($"{note["id"]},\"{text}\",{note["done"]},{note["created_at"]}"); // a date is its text
        });
    }
    ```

=== "Go"

    ```go linenums="1"
    func export() error {
    	file, err := os.Create("notes.csv")
    	if err != nil {
    		return err
    	}
    	defer file.Close()
    	lines := csv.NewWriter(file)
    	lines.Write([]string{"id", "text", "done", "created_at"})
    	err = g.Sys.Db.Gen.QueryByStreamGen(am.Query{Instance: "supabase", Database: "postgres", Collection: "public.notes", Sort: "id"}, func(note am.M) error {
    		return lines.Write([]string{fmt.Sprint(note.Int("id")), note.String("text"), fmt.Sprint(note.Bool("done")), note.String("created_at")}) // a date is its text
    	})
    	if err != nil {
    		return err
    	}
    	lines.Flush()
    	return lines.Error()
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn export(g: &G) -> Result<(), am::Errors> {
        let mut file = File::create("notes.csv")?;
        writeln!(file, "id,text,done,created_at")?;
        g.sys.db.query_by_stream_gen(Query::new("supabase", "postgres", "public.notes").sort("id"), |note| {
            let text = note["text"].as_str().unwrap_or_default().replace('"', "\"\"");
            writeln!(file, "{},\"{}\",{},{}", note["id"], text, note["done"], note["created_at"].as_str().unwrap_or_default())?; // a date is its text
            Ok(())
        })
    }
    ```

=== "Java"

    ```java linenums="1"
    static void export() throws Exception {
        try (var file = new PrintWriter("notes.csv")) {
            file.println("id,text,done,created_at");
            g.sys.db.gen.queryByStreamGen(new Query("supabase", "postgres", "public.notes").sort("id"), note -> {
                String text = note.getString("text").replace("\"", "\"\"");
                file.println(note.getLong("id") + ",\"" + text + "\"," + note.getBoolean("done") + "," + note.getString("created_at")); // a date is its text
            });
        }
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun export() {
        File("notes.csv").printWriter().use { file ->
            file.println("id,text,done,created_at")
            g.sys.db.gen.queryByStreamGen(Query("supabase", "postgres", "public.notes").sort("id")) { note ->
                val text = note.getString("text").replace("\"", "\"\"")
                file.println("${note.getLong("id")},\"$text\",${note.getBoolean("done")},${note.getString("created_at")}") // a date is its text
            }
        }
    }
    ```

Each row is handed to your function before the next one is read. What the function throws (an error it returns, in Go and Rust) ends the call, and the engine stops reading.

## A nightly job, once across your servers { #lock }

Every server of the app runs the job ; the lock lets one of them do it.

=== "TypeScript"

    ```typescript linenums="1"
    async function nightly() {
        const lock = await g.sys.system.getLock({ name: 'nightly-report', ttlSeconds: 600 })
        if (!lock.acquired) return                       // another server has it
        try {
            await g.sys.db.gen.removeByQueryGen({ ...notes, find: { done: true } })
        } finally {
            await g.sys.system.releaseLock(lock)
        }
    }
    ```

=== "Python"

    ```python linenums="1"
    def nightly():
        lock = g.sys.system.get_lock("nightly-report", ttl_seconds=600)
        if not lock.acquired:  # another server has it
            return
        try:
            g.sys.db.gen.remove_by_query_gen("supabase", "postgres", "public.notes", find={"done": True})
        finally:
            g.sys.system.release_lock(lock.token)
    ```

=== "PHP"

    ```php linenums="1"
    function nightly(G $g): void
    {
        $lock = $g->sys->system->getLock('nightly-report', ttlSeconds: 600);
        if (!$lock->acquired) {
            return; // another server has it
        }
        try {
            $g->sys->db->gen->removeByQueryGen('supabase', 'postgres', 'public.notes', find: ['done' => true]);
        } finally {
            $g->sys->system->releaseLock($lock->token);
        }
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task Nightly()
    {
        var lockHeld = await g.Sys.System.GetLock(new GetLock("nightly-report") { TtlSeconds = 600 });
        if (!lockHeld.Acquired) return; // another server has it
        try
        {
            await g.Sys.Db.Gen.RemoveByQueryGen(new RemoveByQuery("supabase", "postgres", "public.notes") { Find = new JsonObject { ["done"] = true } });
        }
        finally
        {
            await g.Sys.System.ReleaseLock(lockHeld.Token!);
        }
    }
    ```

=== "Go"

    ```go linenums="1"
    func nightly() error {
    	lock, err := g.Sys.System.GetLock(am.GetLock{Name: "nightly-report", TtlSeconds: 600})
    	if err != nil || !lock.Acquired { // another server has it
    		return err
    	}
    	defer g.Sys.System.ReleaseLock(lock.Token)
    	_, err = g.Sys.Db.Gen.RemoveByQueryGen(am.RemoveByQuery{Instance: "supabase", Database: "postgres", Collection: "public.notes", Find: am.M{"done": true}})
    	return err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn nightly(g: &G) -> Result<(), am::Errors> {
        let lock = g.sys.system.get_lock(GetLock::new("nightly-report").ttl_seconds(600.0))?;
        if !lock.acquired {
            return Ok(()); // another server has it
        }
        let done = g.sys.db.remove_by_query_gen(RemoveByQuery::new("supabase", "postgres", "public.notes").find(json!({ "done": true })));
        g.sys.system.release_lock(&lock.token)?;
        done.map(|_| ())
    }
    ```

=== "Java"

    ```java linenums="1"
    static void nightly() {
        Lock lock = g.sys.system.getLock(new GetLock("nightly-report").ttlSeconds(600));
        if (!lock.isAcquired()) return; // another server has it
        try {
            g.sys.db.gen.removeByQueryGen(new RemoveByQuery("supabase", "postgres", "public.notes").find(Map.of("done", true)));
        } finally {
            g.sys.system.releaseLock(lock.getToken());
        }
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun nightly() {
        val lock = g.sys.system.getLock(GetLock("nightly-report").ttlSeconds(600.0))
        if (!lock.isAcquired) return // another server has it
        try {
            g.sys.db.gen.removeByQueryGen(RemoveByQuery("supabase", "postgres", "public.notes").find(mapOf("done" to true)))
        } finally {
            g.sys.system.releaseLock(lock.token)
        }
    }
    ```

The lock frees itself after `ttlSeconds`, even when the server which holds it goes away : a crash never blocks the job of the next night.

## A limit for each user { #rate-limit }

!!! info "Part of API Maker Enterprise"
    The rate limits of `g.sys.system` come with [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

=== "TypeScript"

    ```typescript linenums="1"
    async function mayExport(userId: string) {
        const limit = await g.sys.system.rateLimit({ key: `export:${userId}`, maxCalls: 5, windowSeconds: 3600 })
        if (!limit.allowed) throw new Error(`Try again in ${limit.retryAfterSeconds} s`)
    }

    async function forget(userId: string) {
        await g.sys.system.resetRateLimit(`export:${userId}`)
    }
    ```

=== "Python"

    ```python linenums="1"
    def may_export(user_id):
        limit = g.sys.system.rate_limit(f"export:{user_id}", max_calls=5, window_seconds=3600)
        if not limit.allowed:
            raise Exception(f"Try again in {limit.retry_after_seconds} s")


    def forget(user_id):
        g.sys.system.reset_rate_limit(f"export:{user_id}")
    ```

=== "PHP"

    ```php linenums="1"
    function mayExport(G $g, string $userId): void
    {
        $limit = $g->sys->system->rateLimit("export:$userId", maxCalls: 5, windowSeconds: 3600);
        if (!$limit->allowed) {
            throw new AmErrors("Try again in {$limit->retryAfterSeconds} s", 429);
        }
    }

    function forget(G $g, string $userId): void
    {
        $g->sys->system->resetRateLimit("export:$userId");
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task MayExport(string userId)
    {
        var limit = await g.Sys.System.RateLimit(new RateLimit($"export:{userId}", maxCalls: 5, windowSeconds: 3600));
        if (!limit.Allowed) throw new AmErrors($"Try again in {limit.RetryAfterSeconds} s", 429);
    }

    static async Task Forget(string userId) => await g.Sys.System.ResetRateLimit($"export:{userId}");
    ```

=== "Go"

    ```go linenums="1"
    func mayExport(userID string) error {
    	limit, err := g.Sys.System.RateLimit(am.RateLimit{Key: "export:" + userID, MaxCalls: 5, WindowSeconds: 3600})
    	if err != nil {
    		return err
    	}
    	if !limit.Allowed {
    		return fmt.Errorf("try again in %d s", limit.RetryAfterSeconds)
    	}
    	return nil
    }

    func forget(userID string) error {
    	_, err := g.Sys.System.ResetRateLimit("export:" + userID)
    	return err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn may_export(g: &G, user_id: &str) -> Result<(), am::Errors> {
        let limit = g.sys.system.rate_limit(am::RateLimit::new(format!("export:{user_id}"), 5, 3600.0))?;
        if !limit.allowed {
            return Err(am::fail(429, format!("Try again in {} s", limit.retry_after_seconds)));
        }
        Ok(())
    }

    fn forget(g: &G, user_id: &str) -> Result<bool, am::Errors> {
        g.sys.system.reset_rate_limit(&format!("export:{user_id}"))
    }
    ```

=== "Java"

    ```java linenums="1"
    static void mayExport(String userId) {
        Quota limit = g.sys.system.rateLimit(new RateLimit("export:" + userId, 5, 3600));
        if (!limit.isAllowed()) throw new AmErrors("Try again in " + limit.getRetryAfterSeconds() + " s", 429);
    }

    static void forget(String userId) {
        g.sys.system.resetRateLimit("export:" + userId);
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun mayExport(userId: String) {
        val limit = g.sys.system.rateLimit(RateLimit("export:$userId", 5, 3600.0))
        if (!limit.isAllowed) throw AmErrors("Try again in ${limit.retryAfterSeconds} s", 429)
    }

    fun forget(userId: String) {
        g.sys.system.resetRateLimit("export:$userId")
    }
    ```

The count is kept in the engine for all your servers ; `resetRateLimit` forgets it (after a payment, a new plan…).

## Tell the browsers { #live }

A [WebSocket event](/v4/docs/pages/web-socket-event-page.html) of the project (`order-paid`, saved in the admin panel, a file of `api_maker/src/web_socket_events/`) reaches every browser which listens to it :

=== "TypeScript"

    ```typescript linenums="1"
    const told = await g.sys.system.emitEventWS('order-paid', { orderId: 42 })   // how many listeners were told
    ```

=== "Python"

    ```python linenums="1"
    told = g.sys.system.emit_event_ws("order-paid", {"orderId": 42})  # how many listeners were told
    ```

=== "PHP"

    ```php linenums="1"
    $told = $g->sys->system->emitEventWS('order-paid', ['orderId' => 42]); // how many listeners were told
    ```

=== "C#"

    ```csharp linenums="1"
    var told = await g.Sys.System.EmitEventWS("order-paid", new JsonObject { ["orderId"] = 42 }); // how many listeners were told
    ```

=== "Go"

    ```go linenums="1"
    told, err := g.Sys.System.EmitEventWS("order-paid", am.M{"orderId": 42}) // how many listeners were told
    ```

=== "Rust"

    ```rust linenums="1"
    let told = g.sys.system.emit_event_ws("order-paid", json!({ "orderId": 42 }))?; // how many listeners were told
    ```

=== "Java"

    ```java linenums="1"
    long told = g.sys.system.emitEventWS("order-paid", Map.of("orderId", 42)); // how many listeners were told
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val told = g.sys.system.emitEventWS("order-paid", mapOf("orderId" to 42)) // how many listeners were told
    ```

An event the project has not made is an error : `WebSocket event not found`.

## A report in SQL { #sql }

=== "TypeScript"

    ```typescript linenums="1"
    const rows = await g.sys.system.executeQuery({
        instance: 'supabase', database: 'postgres',
        query: { text: 'select done, count(*)::int as count from public.notes where created_at > $1 group by done', values: ['2026-12-01'] },
    })
    ```

=== "Python"

    ```python linenums="1"
    rows = g.sys.system.execute_query(
        "supabase",
        {"text": "select done, count(*)::int as count from public.notes where created_at > $1 group by done", "values": ["2026-12-01"]},
        database="postgres",
    )
    ```

=== "PHP"

    ```php linenums="1"
    $rows = $g->sys->system->executeQuery('supabase', [
        'text' => 'select done, count(*)::int as count from public.notes where created_at > $1 group by done',
        'values' => ['2026-12-01'],
    ], database: 'postgres');
    ```

=== "C#"

    ```csharp linenums="1"
    var rows = await g.Sys.System.ExecuteQuery(new ExecuteQuery("supabase", new JsonObject
    {
        ["text"] = "select done, count(*)::int as count from public.notes where created_at > $1 group by done",
        ["values"] = new JsonArray("2026-12-01"),
    }) { Database = "postgres" });
    ```

=== "Go"

    ```go linenums="1"
    rows, err := g.Sys.System.ExecuteQuery(am.ExecuteQuery{
    	Instance: "supabase", Database: "postgres",
    	Query: am.M{"text": "select done, count(*)::int as count from public.notes where created_at > $1 group by done", "values": []any{"2026-12-01"}},
    })
    ```

=== "Rust"

    ```rust linenums="1"
    let rows = g.sys.system.execute_query(
        ExecuteQuery::new("supabase", json!({
            "text": "select done, count(*)::int as count from public.notes where created_at > $1 group by done",
            "values": ["2026-12-01"],
        }))
        .database("postgres"),
    )?;
    ```

=== "Java"

    ```java linenums="1"
    Object rows = g.sys.system.executeQuery(new ExecuteQuery("supabase", Map.of(
        "text", "select done, count(*)::int as count from public.notes where created_at > $1 group by done",
        "values", List.of("2026-12-01"))).database("postgres"));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val rows = g.sys.system.executeQuery(ExecuteQuery("supabase", mapOf(
        "text" to "select done, count(*)::int as count from public.notes where created_at > $1 group by done",
        "values" to listOf("2026-12-01"),
    )).database("postgres"))
    ```

The values are bound, never written into the text. SQL runs as the project's account, as in a custom API.

## Secrets and encryption { #secrets }

=== "TypeScript"

    ```typescript linenums="1"
    const stripe = await g.sys.system.getSecret('STRIPE_KEY')
    const sealed = await g.sys.system.encrypt({ card: '4242', holder: 'Ada' })
    const opened = await g.sys.system.decrypt(sealed)   // { card: '4242', holder: 'Ada' }
    const digest = await g.sys.system.hash('a password')
    ```

=== "Python"

    ```python linenums="1"
    stripe = g.sys.system.get_secret("STRIPE_KEY")
    sealed = g.sys.system.encrypt({"card": "4242", "holder": "Ada"})
    opened = g.sys.system.decrypt(sealed)  # {"card": "4242", "holder": "Ada"}
    digest = g.sys.system.hash("a password")
    ```

=== "PHP"

    ```php linenums="1"
    $stripe = $g->sys->system->getSecret('STRIPE_KEY');
    $sealed = $g->sys->system->encrypt(['card' => '4242', 'holder' => 'Ada']);
    $opened = $g->sys->system->decrypt($sealed); // card 4242, holder Ada
    $digest = $g->sys->system->hash('a password');
    ```

=== "C#"

    ```csharp linenums="1"
    var stripe = await g.Sys.System.GetSecret("STRIPE_KEY");
    var sealedText = await g.Sys.System.Encrypt(new JsonObject { ["card"] = "4242", ["holder"] = "Ada" });
    var opened = await g.Sys.System.Decrypt(sealedText); // { "card": "4242", "holder": "Ada" }
    var digest = await g.Sys.System.Hash("a password");
    ```

=== "Go"

    ```go linenums="1"
    stripe, err := g.Sys.System.GetSecret("STRIPE_KEY")
    if err != nil {
    	return err
    }
    sealed, err := g.Sys.System.Encrypt(am.M{"card": "4242", "holder": "Ada"})
    if err != nil {
    	return err
    }
    opened, err := g.Sys.System.Decrypt(sealed) // {"card": "4242", "holder": "Ada"} : am.AsM(opened).String("holder")
    if err != nil {
    	return err
    }
    digest, err := g.Sys.System.Hash("a password")
    ```

=== "Rust"

    ```rust linenums="1"
    let stripe = g.sys.system.get_secret("STRIPE_KEY", None)?;
    let sealed = g.sys.system.encrypt(json!({ "card": "4242", "holder": "Ada" }))?;
    let opened = g.sys.system.decrypt(&sealed)?; // { "card": "4242", "holder": "Ada" }
    let digest = g.sys.system.hash("a password")?;
    ```

=== "Java"

    ```java linenums="1"
    Object stripe = g.sys.system.getSecret("STRIPE_KEY");
    String sealed = g.sys.system.encrypt(Map.of("card", "4242", "holder", "Ada"));
    Object opened = g.sys.system.decrypt(sealed); // {card=4242, holder=Ada}
    String digest = g.sys.system.hash("a password");
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val stripe = g.sys.system.getSecret("STRIPE_KEY")
    val sealed = g.sys.system.encrypt(mapOf("card" to "4242", "holder" to "Ada"))
    val opened = g.sys.system.decrypt(sealed) // {card=4242, holder=Ada}
    val digest = g.sys.system.hash("a password")
    ```

- `getSecret` reads a key of the project's secret (`'stripe.apiKey'`, a path with dots), else a variable of the environment the engine allows.
- `encrypt` and `decrypt` use the transfer key of the secret : the one an app can decrypt with.
- `hash` is SHA-256 with the nonce of the secret, in hexadecimal : the value a hashed column stores.

## Keep an answer a while { #cache }

=== "TypeScript"

    ```typescript linenums="1"
    async function rates() {
        const kept = await g.sys.cache.getKey('fx-rates')
        if (kept) return JSON.parse(kept)
        const fresh = (await g.sys.system.callExternalApi({ url: 'https://api.example.com/v1/rates' })).body
        await g.sys.cache.setKey('fx-rates', JSON.stringify(fresh), 300)   // five minutes
        return fresh
    }
    ```

=== "Python"

    ```python linenums="1"
    def rates():
        kept = g.sys.cache.get_key("fx-rates")
        if kept:
            return json.loads(kept)
        fresh = g.sys.system.call_external_api("https://api.example.com/v1/rates").body
        g.sys.cache.set_key("fx-rates", json.dumps(fresh), 300)  # five minutes
        return fresh
    ```

=== "PHP"

    ```php linenums="1"
    function rates(G $g): mixed
    {
        $kept = $g->sys->cache->getKey('fx-rates');
        if ($kept !== null) {
            return json_decode($kept, true);
        }
        $fresh = $g->sys->system->callExternalApi('https://api.example.com/v1/rates')->body;
        $g->sys->cache->setKey('fx-rates', json_encode($fresh), 300); // five minutes
        return $fresh;
    }
    ```

=== "C#"

    ```csharp linenums="1"
    static async Task<JsonNode?> Rates()
    {
        var kept = await g.Sys.Cache.GetKey("fx-rates");
        if (kept is not null) return JsonNode.Parse(kept);
        var fresh = (await g.Sys.System.CallExternalApi(new CallExternalApi("https://api.example.com/v1/rates"))).Body;
        await g.Sys.Cache.SetKey("fx-rates", fresh?.ToJsonString() ?? "null", 300); // five minutes
        return fresh;
    }
    ```

=== "Go"

    ```go linenums="1"
    func rates() (any, error) {
    	kept, err := g.Sys.Cache.GetKey("fx-rates")
    	if err != nil {
    		return nil, err
    	}
    	if kept != nil {
    		var cached any
    		return cached, json.Unmarshal([]byte(*kept), &cached)
    	}
    	answer, err := g.Sys.System.CallExternalApi(am.CallExternalApi{Url: "https://api.example.com/v1/rates"})
    	if err != nil {
    		return nil, err
    	}
    	text, _ := json.Marshal(answer.Body)
    	_, err = g.Sys.Cache.SetKey("fx-rates", string(text), 300) // five minutes
    	return answer.Body, err
    }
    ```

=== "Rust"

    ```rust linenums="1"
    fn rates(g: &G) -> Result<Value, am::Errors> {
        if let Some(kept) = g.sys.cache.get_key("fx-rates")? {
            return Ok(am::serde_json::from_str(&kept)?);
        }
        let fresh = g.sys.system.call_external_api(CallExternalApi::new("https://api.example.com/v1/rates"))?.body;
        g.sys.cache.set_key("fx-rates", &fresh.to_string(), Some(300))?; // five minutes
        Ok(fresh)
    }
    ```

=== "Java"

    ```java linenums="1"
    static Object rates() {
        String kept = g.sys.cache.getKey("fx-rates");
        if (kept != null) return Json.parse(kept);
        Object fresh = g.sys.system.callExternalApi(new CallExternalApi("https://api.example.com/v1/rates")).getBody();
        g.sys.cache.setKey("fx-rates", Json.stringify(fresh), 300); // five minutes
        return fresh;
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    fun rates(): Any? {
        val kept = g.sys.cache.getKey("fx-rates")
        if (kept != null) return Json.parse(kept)
        val fresh = g.sys.system.callExternalApi(CallExternalApi("https://api.example.com/v1/rates")).body
        g.sys.cache.setKey("fx-rates", Json.stringify(fresh), 300) // five minutes
        return fresh
    }
    ```

A key is text, kept in the Redis of the engine for every server of the app ; it goes away after its seconds.

## Another API, with retries { #external }

=== "TypeScript"

    ```typescript linenums="1"
    const answer = await g.sys.system.callExternalApi({
        url: 'https://api.example.com/v1/invoices',
        method: 'POST',
        headers: { authorization: `Bearer ${await g.sys.system.getSecret('INVOICES_TOKEN')}` },
        body: { amount: 120, currency: 'EUR' },
        retry: 3,
    })
    console.log(answer.statusCode, answer.body)
    ```

=== "Python"

    ```python linenums="1"
    answer = g.sys.system.call_external_api(
        "https://api.example.com/v1/invoices",
        method="POST",
        headers={"authorization": f"Bearer {g.sys.system.get_secret('INVOICES_TOKEN')}"},
        body={"amount": 120, "currency": "EUR"},
        retry=3,
    )
    print(answer.status_code, answer.body)
    ```

=== "PHP"

    ```php linenums="1"
    $answer = $g->sys->system->callExternalApi(
        'https://api.example.com/v1/invoices',
        method: 'POST',
        headers: ['authorization' => 'Bearer ' . $g->sys->system->getSecret('INVOICES_TOKEN')],
        body: ['amount' => 120, 'currency' => 'EUR'],
        retry: 3,
    );
    echo $answer->statusCode, ' ', json_encode($answer->body), PHP_EOL;
    ```

=== "C#"

    ```csharp linenums="1"
    var token = await g.Sys.System.GetSecret("INVOICES_TOKEN");
    var answer = await g.Sys.System.CallExternalApi(new CallExternalApi("https://api.example.com/v1/invoices")
    {
        Method = "POST",
        Headers = new JsonObject { ["authorization"] = $"Bearer {token}" },
        Body = new JsonObject { ["amount"] = 120, ["currency"] = "EUR" },
        Retry = 3,
    });
    Console.WriteLine($"{answer.StatusCode} {answer.Body?.ToJsonString()}");
    ```

=== "Go"

    ```go linenums="1"
    token, err := g.Sys.System.GetSecret("INVOICES_TOKEN")
    if err != nil {
    	return err
    }
    answer, err := g.Sys.System.CallExternalApi(am.CallExternalApi{
    	Url:     "https://api.example.com/v1/invoices",
    	Method:  "POST",
    	Headers: am.M{"authorization": fmt.Sprint("Bearer ", token)},
    	Body:    am.M{"amount": 120, "currency": "EUR"},
    	Retry:   3,
    })
    if err != nil {
    	return err
    }
    fmt.Println(answer.StatusCode, answer.Body)
    ```

=== "Rust"

    ```rust linenums="1"
    let token = g.sys.system.get_secret("INVOICES_TOKEN", None)?;
    let answer = g.sys.system.call_external_api(
        CallExternalApi::new("https://api.example.com/v1/invoices")
            .method("POST")
            .headers(json!({ "authorization": format!("Bearer {}", token.as_str().unwrap_or_default()) }))
            .body(json!({ "amount": 120, "currency": "EUR" }))
            .retry(3),
    )?;
    println!("{} {}", answer.status_code, answer.body);
    ```

=== "Java"

    ```java linenums="1"
    ExternalApiResponse answer = g.sys.system.callExternalApi(new CallExternalApi("https://api.example.com/v1/invoices")
        .method("POST")
        .headers(Map.of("authorization", "Bearer " + g.sys.system.getSecret("INVOICES_TOKEN")))
        .body(Map.of("amount", 120, "currency", "EUR"))
        .retry(3));
    System.out.println(answer.getStatusCode() + " " + answer.getBody());
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val answer = g.sys.system.callExternalApi(
        CallExternalApi("https://api.example.com/v1/invoices")
            .method("POST")
            .headers(mapOf("authorization" to "Bearer ${g.sys.system.getSecret("INVOICES_TOKEN")}"))
            .body(mapOf("amount" to 120, "currency" to "EUR"))
            .retry(3),
    )
    println("${answer.statusCode} ${answer.body}")
    ```

The engine sends it, with the timeouts and the retries the call asks for : the statuses 408, 429, 500, 502, 503 and 504 are tried again, and a request which got no answer. [Call external API](/v4/examples/sys/system/callExternalApi.html) has forms, files, OAuth 2 and calls in parallel.

## Errors { #errors }

A call which fails throws the list of its errors, as in a custom API. The `code` of an error is its status, or the code of the database (`42P01`) : read it from the error itself. The code of the exception (`refused.code`, `Code()`, `getCode()`…) is a number : it can not hold a code of the database.

=== "TypeScript"

    ```typescript linenums="1"
    try {
        await g.sys.db.gen.getAllGen({ ...notes, collection: 'public.nothing' })
    } catch (errors: any) {
        console.error(errors[0].code, errors[0].message)   // 42P01 relation "public.nothing" does not exist
    }
    ```

=== "Python"

    ```python linenums="1"
    try:
        g.sys.db.gen.get_all_gen("supabase", "postgres", "public.nothing")
    except Errors as refused:
        print(refused.errors[0]["code"], refused.message)  # 42P01 relation "public.nothing" does not exist
    ```

=== "PHP"

    ```php linenums="1"
    try {
        $g->sys->db->gen->getAllGen('supabase', 'postgres', 'public.nothing');
    } catch (AmErrors $refused) {
        echo $refused->errors[0]['code'], ' ', $refused->getMessage(), PHP_EOL; // 42P01 relation "public.nothing" does not exist
    }
    ```

=== "C#"

    ```csharp linenums="1"
    try
    {
        await g.Sys.Db.Gen.GetAllGen(new GetAll("supabase", "postgres", "public.nothing"));
    }
    catch (AmErrors refused)
    {
        Console.WriteLine($"{refused.Json[0]?["code"]} {refused.Message}"); // 42P01 relation "public.nothing" does not exist
    }
    ```

=== "Go"

    ```go linenums="1"
    _, err := g.Sys.Db.Gen.GetAllGen(am.GetAll{Instance: "supabase", Database: "postgres", Collection: "public.nothing"})
    var refused *am.Errors
    if errors.As(err, &refused) {
    	fmt.Println(refused.List[0]["code"], refused.Error()) // 42P01 relation "public.nothing" does not exist
    }
    ```

=== "Rust"

    ```rust linenums="1"
    if let Err(refused) = g.sys.db.get_all_gen(GetAll::new("supabase", "postgres", "public.nothing")) {
        println!("{} {}", refused.list[0]["code"], refused.message()); // "42P01" relation "public.nothing" does not exist
    }
    ```

=== "Java"

    ```java linenums="1"
    try {
        g.sys.db.gen.getAllGen(new GetAll("supabase", "postgres", "public.nothing"));
    } catch (AmErrors refused) {
        System.out.println(refused.errors.get(0).get("code") + " " + refused.getMessage()); // 42P01 relation "public.nothing" does not exist
    }
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    try {
        g.sys.db.gen.getAllGen(GetAll("supabase", "postgres", "public.nothing"))
    } catch (refused: AmErrors) {
        println("${refused.errors[0]["code"]} ${refused.message}") // 42P01 relation "public.nothing" does not exist
    }
    ```

The whole answer does not throw : it says `success`, `statusCode` and `errors`. Ask for it with `true` after the arguments in TypeScript, and with `full` in the other languages :

=== "TypeScript"

    ```typescript linenums="1"
    const answer = await g.sys.db.gen.getAllGen({ ...notes, collection: 'public.nothing' }, true)
    if (!answer.success) console.error(answer.statusCode, answer.errors?.[0]?.message)
    ```

=== "Python"

    ```python linenums="1"
    answer = g.sys.db.gen.full.get_all_gen("supabase", "postgres", "public.nothing")
    if not answer.success:
        print(answer.status_code, answer.errors[0].message)
    ```

=== "PHP"

    ```php linenums="1"
    $answer = $g->sys->db->gen->full->getAllGen('supabase', 'postgres', 'public.nothing');
    if (!$answer->success) {
        echo $answer->statusCode, ' ', $answer->errors[0]->message, PHP_EOL;
    }
    ```

=== "C#"

    ```csharp linenums="1"
    var answer = await g.Sys.Db.Gen.Full.GetAllGen(new GetAll("supabase", "postgres", "public.nothing"));
    if (!answer.Success) Console.WriteLine($"{answer.StatusCode} {answer.Errors[0].Message}");
    ```

=== "Go"

    ```go linenums="1"
    answer, err := g.Sys.Db.Gen.Full.GetAllGen(am.GetAll{Instance: "supabase", Database: "postgres", Collection: "public.nothing"})
    if err == nil && !answer.Success {
    	fmt.Println(answer.StatusCode, answer.Errors[0].Message)
    }
    ```

=== "Rust"

    ```rust linenums="1"
    if let Ok(answer) = g.sys.db.full.get_all_gen(GetAll::new("supabase", "postgres", "public.nothing")) {
        if !answer.success {
            println!("{} {}", answer.status_code, answer.errors[0].message.clone().unwrap_or_default());
        }
    }
    ```

=== "Java"

    ```java linenums="1"
    ApiResponse<List<JsonObject>> answer = g.sys.db.gen.full.getAllGen(new GetAll("supabase", "postgres", "public.nothing"));
    if (!answer.isSuccess()) System.out.println(answer.getStatusCode() + " " + answer.getErrors().get(0).getMessage());
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val answer = g.sys.db.gen.full.getAllGen(GetAll("supabase", "postgres", "public.nothing"))
    if (!answer.isSuccess) println("${answer.statusCode} ${answer.errors[0].message}")
    ```

## Python in coroutines : FastAPI { #python }

A route of FastAPI, with the `g` of coroutines (`acreate_g`) : each call is awaited, and the function of a stream may be a coroutine.

```python linenums="1"
from contextlib import asynccontextmanager

from fastapi import FastAPI
from api_maker_client.g import acreate_g

g = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global g
    async with await acreate_g() as g:
        yield


app = FastAPI(lifespan=lifespan)


@app.get("/notes")
async def open_notes(page: int = 0):
    answer = await g.sys.db.gen.full.get_all_gen("supabase", "postgres", "public.notes", find={"done": False}, sort="-id", skip=page * 20, limit=20, get_total_count=True)
    return {"rows": answer.data, "total": answer.total_count}


@app.get("/export")
async def export():
    rows = []
    await g.sys.db.gen.query_by_stream_gen({"instance": "supabase", "database": "postgres", "collection": "public.notes"}, rows.append)
    return {"count": len(rows)}
```

How each language finds the engine, its packages and its types : [`g` in your app](/v4/docs/supabase/g.html#languages).
