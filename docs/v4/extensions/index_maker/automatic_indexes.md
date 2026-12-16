---
title: Automatic indexes
description: Index Maker in automatic mode records the queries of your APIs, creates the indexes slow queries need, and adds them to the migration script am_index_maker.
keywords: automatic, indexes, Index Maker, database indexes, automatic indexes, explain, scanning period, am_index_maker, API Maker
---

### Automatic indexes (v3.3.0+)

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

- Switch the automatic mode on and Index Maker works on its own : it records the database queries of your APIs at regular intervals, asks the database with explain which ones use no index, and gives an index to the queries that are slow or frequent on tables that are big enough.
- Every index it decides on goes to two places : the database of the server that decided it (optional), and the migration script **`am_index_maker`**, so every other environment creates the same index on its next deploy.
- It is in the **Index Maker** menu of the admin panel : the **Automatic indexes** panel next to the scanning periods.

<!-- am-video: automatic-indexes -->

## The panel

- **The switch** turns the mode on and off for the account (an admin or a developer account has its own periods, script and settings). Turned off, the automatic period which records ends at once : nothing more is recorded. What it recorded stays : **Evaluate last period** evaluates it, or the mode does once it is on again.
- **Scan now** starts an automatic scanning period at once instead of waiting for the next one. A period planned to start soon starts now instead, and the ones after it follow it.
- **Evaluate last period** runs the evaluation of the last automatic period again.
- **Script** opens the entries of `am_index_maker` : remove one, open the code, run the script on this server.
- **Run here** runs the script on this server, like the play button of the migrations page.
- The panel shows the period recording right now, the periods planned to start (**planned · starts in …**), when the next one is due, and how many indexes were written and created.
- **What it decided** lists the newest decisions, each with why : an index created here or written to the script, a query ignored (small table, fast and rare, covered by an index already...), an index the database refused. **All decisions** opens the whole list in three tabs : **Indexed** (every index of the script the mode wrote, and whether this server has it), **Ignored** and **Failed** (the newest decision about every query shape of the kept periods). A row opens the period which decided it.
- The panel reads its status every 30 seconds, every 10 seconds when a period is about to start, end or be evaluated, and never while the page is hidden. A period the mode starts, ends or evaluates shows up in the grid of scanning periods on its own, newest first.

## What it does, step by step

1. **Record.** A scanning period named `Automatic <date>` records the database APIs of every instance for `scanWindowMinutes`. It costs what a scanning period costs : each watched call is counted in memory, and the counts are written every 2 seconds, one write per query shape. Only while it records.
2. **Explain.** A few seconds after the period ends (the calls every server recorded at its end are written first), every recorded query shape is run through `explain` on its database, like the index analysis of a scanning period. Only the shapes that use no index go on (`includePartialIndexQueries` adds the ones that use part of an index). A shape which uses part of an index while that setting is off is listed as `USES_INDEX`, and one the database could not check (explain failed, the instance is gone) as `NOT_CHECKED`, each with why.
3. **Decide.** For every shape, in the order of the queries that matter most (calls × time) :
    - the collection is not in `excludedCollections` ;
    - the query is worth it : slower than `minAvgQueryTimeMS` on average, **or** called at least `minQueryCount` times ;
    - the table is big enough : `minTableRows` rows or more. The size comes from the catalog and a count bounded by `minTableRows`, so a big table is never counted to its end ;
    - the fields of the index : the equality fields first, then the `$in` fields, then one range or pattern field, at most `maxFieldsPerIndex`. A field of a type the database can not index (TEXT and BLOB on MySQL, json on PostgreSQL, CLOB on Oracle, `varchar(max)` on SQL Server...) is dropped ;
    - no existing index of the table starts with those fields, the script does not hold them already, and the table stays under `maxIndexesPerTable`.
4. **Create.** With `applyOnThisServer`, the index is created on the database of this server right away, with the name Index Maker gives it. An index the database refuses stays out of the script. An index the script holds already but this server does not have (somebody dropped it, or the script ran here before it held it) is created again here, with the name of the script.
5. **Write.** The definitions are written into the JSON list of `am_index_maker`, and the script is marked "not executed" on this server so that every environment runs it on its next deploy.
6. **Keep going.** The next period starts `scanEveryMinutes` after the previous one ended. It is written up to two minutes before it starts, with the moment it starts : every server starts and ends it by the clock. With `scanEveryMinutes` at `0` the next period starts at the very moment the previous one ends, so the queries are recorded without a break, and each period is evaluated while the next one records. Old automatic periods are removed beyond `keepAutomaticPeriods`, with their recorded queries.

Every decision is kept on the period : open it in the scanning periods grid, tab **Automatic indexes**, to see for each query shape what was decided and why (`APPLIED`, `WRITTEN`, `SMALL_TABLE`, `NOT_WORTH_IT`, `COVERED_BY_EXISTING_INDEX`, `ALREADY_IN_SCRIPT`, `TOO_MANY_INDEXES`, `NO_INDEXABLE_FIELD`, `UNSUPPORTED_SHAPE`, `EXCLUDED_COLLECTION`, `USES_INDEX`, `NOT_CHECKED`, `TABLE_NOT_READABLE`, `FAILED`). **All decisions** in the panel gathers them across the kept periods.

- Changing the settings moves the planned periods at once : another window, another pause. A change of the settings never starts a period ; the loop does, within a minute. Turning the mode off ends the period which records and removes the planned ones.

## Settings

- The settings are kept on the account (`settings.indexMaker`), so they travel with the project in git. A number outside its limits is brought back inside them, never refused.

| Setting | Default | Limits | Meaning |
|---|---|---|---|
| `autoIndexEnabled` | `false` | | The master switch. Off, nothing runs on its own ; the script, the suggestions and the index form still work by hand. |
| `applyOnThisServer` | `true` | | Besides the script, create the index on the database of this server as soon as it is decided. |
| `scanEveryMinutes` | `360` | 0 to 43200 | The pause between two automatic periods : the next one starts this long after the previous one ended. `0` : at the moment it ends, one period after the other. |
| `scanWindowMinutes` | `30` | 1 to 1440 | How long an automatic period records. |
| `minTableRows` | `10000` | 0 to 10⁹ | A table with fewer rows gets no index : a scan of a small table is cheap and every index costs on writes. |
| `minAvgQueryTimeMS` | `100` | 0 to 600000 | A query shape slower than this, on average, gets an index. |
| `minQueryCount` | `50` | 1 to 10⁸ | A query shape called at least this often during the period gets an index even when it is fast : the table grows. |
| `maxFieldsPerIndex` | `3` | 1 to 8 | Fields of a compound index : the equality fields first, then the ranges, the rest is dropped. |
| `maxIndexesPerTable` | `12` | 1 to 64 | A table that already carries this many indexes gets no more. |
| `includePartialIndexQueries` | `false` | | Also look at the shapes that use part of an index, not only the ones without any. |
| `keepAutomaticPeriods` | `3` | 1 to 50 | Older automatic periods, with their recorded queries, are removed. With periods of a minute, keep more of them : **All decisions** shows what the kept periods decided. |
| `excludedCollections` | `[]` | | `instance:database:collection` patterns, `*` for any part. For a multi-tenant instance, the plain name of the instance. |
| `logInternalQueries` | `true` | | Also record the queries API Maker runs on its own (deep populate, unique checks). |

## The migration script `am_index_maker`

- It is a normal migration script of the account, on the **Databases migration** page, created the first time the mode is switched on (or the first time an entry is added by hand). It can not be deleted while Index Maker uses it ; remove its entries from the Index Maker page instead.
- Index Maker only rewrites the JSON between the two markers. Edit the code outside them as you like, or add your own entries to the list (keep the JSON valid).
- Every environment that pulls the repository runs the script on deploy. An index which exists already is reported as `EXISTS` and left alone, so the script can run again and again. A failed index is reported to the deploy after every other index of the list was created.

```ts linenums="1"
import * as T from 'types';

// <am-index-maker-indexes>
const INDEXES: T.IIndexMakerScriptEntry[] = [
    {
        "instance": "mysql8",
        "database": "inventory",
        "collection": "orders",
        "name": "am_ix_orders_customer_id_status_3f9a1c",
        "fields": [{ "name": "customer_id" }, { "name": "status" }],
        "operation": "CREATE",
        "source": "AUTOMATIC",
        "reason": "Called 1,240 times, 310 ms on average, orders has 2,400,000 rows.",
        "addedAt": "2026-09-29T10:15:00.000Z",
        "scanningPeriodId": "6abbacb0bc471602b5f71099"
    }
];
// </am-index-maker-indexes>

async function main(g: T.IAMGlobal) {
    const creates = INDEXES.filter(e => (e.operation || 'CREATE') === 'CREATE');
    const results = await g.sys.system.createIndexes({
        indexes: creates,
        ifNotExists: true,
        continueOnError: true,
        skipUnindexable: true,
        source: 'MIGRATION_SCRIPT',
    });
    // ... DROP entries go through g.sys.system.dropIndexes, table by table
}
module.exports = main;
```

| Entry field | Meaning |
|---|---|
| `instance` | Instance name. `crm::acme` names the tenant `acme` of the multi-tenant instance `crm`. |
| `database` | Database name, as the account sees it (database name masking is applied). |
| `collection` or `table` | The table. PostgreSQL : `public.orders`, SQL Server : `dbo.orders`. |
| `name` | Index name. Missing : Index Maker builds one (see below). |
| `fields` | `[{ "name": "status", "order": "ASC" }]`. Orders : `ASC`, `DESC`, `HASHED` (MongoDB), `TEXT` (MongoDB) ; `nullsFirst: true` on PostgreSQL. |
| `unique` | A unique index. |
| `type` | MySQL : `FULLTEXT`, `SPATIAL` ; SQL Server : `CLUSTERED`, `XML`, `SPATIAL` ; PostgreSQL : `hash`, `gin`, `gist`, `spgist`, `brin`. Plain when missing. |
| `method` | MySQL : `BTREE`, `HASH`, `RTREE`. |
| `operation` | `CREATE` (default) or `DROP` (the name is enough). |
| `source`, `reason`, `addedAt`, `scanningPeriodId` | Who added the entry and why ; for people, not for the database. |

### Index names

- `am_ix_<table>_<fields>_<hash>`, `am_ixu_` for a unique index. The same fields give the same name in every environment, so `EXISTS` is found by name first and by fields second.
- The name is cut to the shortest limit of the database : 100 characters on MongoDB, 64 on MySQL and MariaDB, 128 on SQL Server, 63 on PostgreSQL, 30 on Oracle. The hash keeps cut names apart.

## By hand : suggestions and the index form

- **Suggestions** of a scanning period : select the shapes and click **Add to script**. Index Maker turns each shape into a definition the way the automatic mode does (without the thresholds : you chose them) and adds it to the script.
- **The index form** shows every field of the table with whether a plain index can hold it and why not, the indexes the table already has and its size. The name is built from the fields ; the switch **Also write it to the migration script** (on by default) adds the index to `am_index_maker` after creating it.
- **Index logs** keep who created or dropped every index : the form (`UI`), a suggestion (`SUGGESTION`), the automatic mode (`AUTOMATIC`), custom code (`SYSTEM_API`) or the script on deploy (`MIGRATION_SCRIPT`), with the reason and the scanning period.

## From your code

- The same three operations are system APIs, for custom APIs, schedulers and your own migration scripts : [createIndexes](/v4/docs/apis-all/system-apis/system-generated-create-indexes-api.html#from-code), [dropIndexes](/v4/docs/apis-all/system-apis/system-generated-drop-indexes-api.html#from-code) and [getIndexes](/v4/docs/apis-all/system-apis/system-generated-get-indexes-api.html#from-code). They are also HTTP APIs : `POST /api/system-api/user-path/create-indexes`, `/drop-indexes`, `/get-indexes`.
- `createIndexes` and `dropIndexes` change the database : the APIs Security Report lists them with the other sensitive system APIs, so give them only to the groups that need them.

## Safe on every version

- The statements Index Maker runs are the plain `CREATE INDEX` and `DROP INDEX` of each database, without `IF NOT EXISTS` (PostgreSQL 9.5+ only, MySQL never) : the existence check is made in code from the catalog, so the same script works on every version API Maker supports.
- Identifiers are quoted on Oracle (`"INVENTORY"."am_ix_..."`) and bracketed on SQL Server (`[dbo].[orders]`), so tables with lower-case or mixed-case names work.
- A field the database can not put in a plain index is `SKIPPED` before the database is asked, with the reason : TEXT and BLOB (a prefix is needed) and JSON on MySQL and MariaDB ; `text`, `ntext`, `image`, `xml`, the spatial types, `(n)varchar(max)`, `varbinary(max)` and keys over 900 bytes on SQL Server ; `json`, `xml`, the geometric types, `tsvector` on PostgreSQL ; LOBs, LONG, XMLTYPE and SDO_GEOMETRY on Oracle ; a primary key everywhere.

## Performance

- While no scanning period records, nothing changes for a request : the periods which ended are not even read.
- While one records, a watched call is counted in memory, in a few microseconds. The counts are written every 2 seconds, one write per query shape, whatever the number of calls. A sample keeps the timings of its first 200 calls and a query shape its first 100 samples : a busy API never makes a document grow without end.
- A system API called from code keeps its fast path while a period records, unless that period records this system API. The periods of the automatic mode record the APIs of tables only.
- The loop wakes once a minute on every server, but one server of the whole cluster does the work (a Redis claim of the minute), and its tick is one small read of the accounts with the mode on. It plans the periods of every account first, then evaluates : an evaluation which builds indexes for minutes never delays a period.
- The evaluation runs once per period, at its end. It reads the catalog of the tables, never the rows beyond `minTableRows`. It asks `explain` about 4 shapes at a time : a few connections of the pool of the instance, never the whole pool, and no burst of new connections.
- Periods which follow each other record the same queries. The automatic evaluations ask the database about a shape once in 10 minutes, and read a table once in 5 minutes. An index made or dropped through API Maker (Index Maker, the index form, the code, the script) is seen at the next evaluation. **Evaluate last period** and **Check index usage again** always ask the databases.
- A period planned a minute or more before it starts, and an old period removed, is no event for the servers of the cluster : each reads the periods of its accounts within a minute anyway. Recording without a break costs what one recording period costs.
- The indexes are built without blocking the writes of their tables where the database can : `CONCURRENTLY` on PostgreSQL, `ONLINE` on SQL Server (editions which have it) and Oracle, online DDL on MySQL and MariaDB (InnoDB), and the builds of MongoDB. One index at a time.

👉 Index Maker is part of API Maker : there is nothing more to install.<br/>
