---
title: "PostgreSQL Error Codes (SQLSTATE) and HTTP Status"
description: "All 252 error codes of PostgreSQL 18 with what they mean, what to do, and the HTTP status PostgREST and Supabase answer: 23505, 42P01, 42501, 40001, 57014."
faq: true
keywords: postgresql error codes, postgres sqlstate, sqlstate list, 23505, 23503, 42P01, 42703, 42501, 42601, 22P02, 40001, 40P01, 53300, 57014, 25P02, 08006, 28P01, 3D000, postgrest http status, supabase postgres error, postgres error code to http status
---

# PostgreSQL error codes

Every error of PostgreSQL has a code of five characters, its SQLSTATE. The first two are the class : `23` is a constraint, `42` a wrong statement, `40` a transaction to run again. This page has all 252 of them, with what to do, and the HTTP status a REST API on PostgreSQL answers.

!!! abstract "In short"
    - Ask your program for the code, not for the text : the text changes with the language of the server.
    - `40001` and `40P01` : run the transaction again. `08…` and `57P01` : connect again.
    - The statuses are measured : we raised each code through PostgREST 16.8, the REST API of Supabase.

--8<-- "docs/v4/common/error-finder-postgresql.html"

## The ones people meet most { #most }

| Code | Name | In one line |
|---|---|---|
| [`23505`](#23505) | unique_violation | The value is taken. `ON CONFLICT` updates the row in its place. |
| [`23503`](#23503) | foreign_key_violation | The row it points at is missing, or a deleted row still has children. |
| [`23502`](#23502) | not_null_violation | A required value is missing. |
| [`42P01`](#42p01) | undefined_table | No such table, or it is in another schema. |
| [`42703`](#42703) | undefined_column | No such column, or a text in double quotes. |
| [`42501`](#42501) | insufficient_privilege | No right on the table, or a policy said no. |
| [`42601`](#42601) | syntax_error | The statement is written wrong. |
| [`22P02`](#22p02) | invalid_text_representation | `undefined` where a uuid or a number belongs. |
| [`42883`](#42883) | undefined_function | No operator for these two types : cast one side. |
| [`25P02`](#25p02) | in_failed_sql_transaction | An earlier statement failed : look at that one. |
| [`40P01`](#40p01) | deadlock_detected | Two transactions waited for each other. |
| [`53300`](#53300) | too_many_connections | Use a pool. |
| [`57014`](#57014) | query_canceled | The time limit was reached. |
| [`28P01`](#28p01) | invalid_password | The password, or its percent-encoding. |

The real messages of these errors, and the codes of MySQL, SQL Server and Oracle beside them : [database error codes compared](/v4/docs/databases/error-codes.html).

## How to read the code { #read }

=== "Node.js"

    ```ts
    import pg from 'pg';

    try {
        await pool.query('INSERT INTO customers (email) VALUES ($1)', [email]);
    } catch (e) {
        if (e instanceof pg.DatabaseError && e.code === '23505') return 'This e-mail is taken';
        throw e;
    }
    ```

=== "supabase-js"

    ```ts
    const { error } = await supabase.from('customers').insert({ email });
    if (error?.code === '23505') return 'This e-mail is taken';
    ```

=== "SQL"

    ```sql
    DO $$
    BEGIN
        INSERT INTO customers (email) VALUES ('ana@example.com');
    EXCEPTION WHEN unique_violation THEN        -- or : WHEN SQLSTATE '23505'
        RAISE NOTICE 'taken : %', SQLERRM;
    END $$;
    ```

=== "psql"

    ```text
    \set VERBOSITY verbose
    SELECT * FROM invoices;
    ERROR:  42P01: relation "invoices" does not exist
    ```

[All drivers](/v4/docs/databases/error-codes.html#drivers) : where Python, Go, Java, .NET, PHP, Ruby and Rust keep it.

## Every code { #all }

**Status** is what PostgREST answers. `P0001` can have another one : a function which raises `PT402` answers `402`.

<div class="am-codes" markdown>

--8<-- "docs/v4/common/data/postgresql-errors.md"

</div>

## Questions

### Why is a deadlock a 500 and not a 503?

PostgREST answers `500` for the whole class `40`. For the caller it means the same : send the request again. An API of your own can answer `503` with `Retry-After`.

### Why do I get 401 for 42501, and somebody else 403?

It is the same refusal. PostgREST answers `401` to a visitor, who could sign in, and `403` to somebody who is signed in and still may not.

### Can I raise a code of my own?

Yes : `RAISE EXCEPTION 'The order is closed' USING ERRCODE = 'P0001'`, or any five characters in capitals and digits. Stay away from the classes of the list above. `PT` and three digits set the HTTP status in PostgREST.

## As data { #data }

All 252 codes, with their class, statuses and advice : [JSON](/data/postgresql_error_codes.json), [CSV](/data/postgresql_error_codes.csv). Free to use, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

The codes and their names come from `errcodes.txt` of PostgreSQL 18.7. The statuses were measured on 31 December 2026, one call as a visitor and one as a signed-in user for each code. [The program is open](https://github.com/SAVA-Info-Systems-Pvt-Ltd/api-maker-docs/tree/main/build/database-facts).

## Related

- [Database error codes compared](/v4/docs/databases/error-codes.html) · [Supabase error codes](/v4/docs/supabase/error-codes.html) · [Row Level Security](/v4/docs/supabase/policies.html) · [PostgreSQL connection string](/v4/docs/Database-connection-string/postgres-connection-strings.html) · [MySQL to PostgreSQL data types](/v4/docs/databases/mysql-to-postgresql-data-types.html)
