### Deadlock : 1213, 40P01, 1205, ORA-00060 { #deadlock data-toc-label="Deadlock" }

Two transactions wait for each other. The database ended one of them, and all of its work is undone : run the whole transaction again. Touch the rows in the same order everywhere, and it becomes rare.

Trying again helps. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1213`<br>`ER_LOCK_DEADLOCK`, SQLSTATE `40001` | `Deadlock found when trying to get lock; try restarting transaction` |
| PostgreSQL | `40P01`<br>`deadlock_detected` | `deadlock detected` |
| SQL Server | `1205` | `Transaction (Process ID …) was deadlocked on lock resources with another process and has been chosen as the deadlock victim. Rerun the transaction.` |
| Oracle | `ORA-00060` | `deadlock detected while waiting for resource` |

Seen with : `two transactions, each changes the row the other one changed`

### Lock wait timeout : 1205, 55P03, 1222, ORA-00054 { #lock-timeout data-toc-label="Lock wait timeout" }

Another transaction holds the row, and the wait is over. Look for the transaction which stays open : often code which waits for something else between BEGIN and COMMIT.

Trying again helps. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MySQL and MariaDB | `1205`<br>`ER_LOCK_WAIT_TIMEOUT`, SQLSTATE `HY000` | `Lock wait timeout exceeded; try restarting transaction` |
| PostgreSQL | `55P03`<br>`lock_not_available` | `canceling statement due to lock timeout` |
| SQL Server | `1222` | `Lock request time out period exceeded.` |
| Oracle | `ORA-00054` | `Failed to acquire a lock (Type: "…", Name: "…", Description: "…") because it is currently held by another session. The resource being locked can be identified by 589842 ("…") and 716 ("…")` |

Seen with : `an UPDATE of a row which an open transaction changed`

### Row locked, NOWAIT : 3572, 1205, 55P03, 1222, ORA-00054 { #locked-nowait data-toc-label="Row locked, NOWAIT" }

The row is locked, and the statement does not wait. What NOWAIT is for. SKIP LOCKED passes over such rows : a queue of jobs wants that.

Trying again helps. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `3572`<br>`ER_LOCK_NOWAIT`, SQLSTATE `HY000` | `Statement aborted because lock(s) could not be acquired immediately and NOWAIT is set.` |
| MariaDB | `1205`<br>`ER_LOCK_WAIT_TIMEOUT`, SQLSTATE `HY000` | `Lock wait timeout exceeded; try restarting transaction` |
| PostgreSQL | `55P03`<br>`lock_not_available` | `could not obtain lock on row in relation "…"` |
| SQL Server | `1222` | `Lock request time out period exceeded.` |
| Oracle | `ORA-00054` | `Failed to acquire a lock (Type: "…", Name: "…", Description: "…") because it is currently held by another session. The resource being locked can be identified by 655376 ("…") and 680 ("…")` |

Seen with : `SELECT … FOR UPDATE NOWAIT of a row which an open transaction changed`

### Could not serialize : 1020, 40001, 3960, ORA-08177, 112 { #serialization data-toc-label="Could not serialize" }

Another transaction changed the row first. Run the whole transaction again, its reads too : this is how these levels of isolation work.

Trying again helps. An API answers `503 Service Unavailable`.

| Database | Code | What it says |
|---|---|---|
| MariaDB | `1020`<br>`ER_CHECKREAD`, SQLSTATE `HY000` | `Record has changed since last read in table '…'` |
| PostgreSQL | `40001`<br>`serialization_failure` | `could not serialize access due to concurrent update` |
| SQL Server | `3960` | `Snapshot isolation transaction aborted due to update conflict.` |
| Oracle | `ORA-08177` | `can't serialize access for this transaction` |
| MongoDB | `112`<br>`WriteConflict` | `Caused by :: Write conflict during plan execution and yielding is disabled. :: Please retry your operation or multi-document transaction.` |

REPEATABLE READ of MySQL lets the second write win. SERIALIZABLE makes it wait, or a deadlock.  

Seen with : `an UPDATE of a row which another transaction changed after this one read it`

### Statement timeout : 3024, 1969, 57014, 50 { #statement-timeout data-toc-label="Statement timeout" }

The statement ran longer than it may. Read its plan : an index is missing, or it reads far more rows than it needs.

Trying again helps later, not at once. An API answers `504 Gateway Timeout`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `3024`<br>`ER_QUERY_TIMEOUT`, SQLSTATE `HY000` | `Query execution was interrupted, maximum statement execution time exceeded` |
| MariaDB | `1969`<br>`ER_STATEMENT_TIMEOUT`, SQLSTATE `70100` | `Query execution was interrupted (max_statement_time exceeded)` |
| PostgreSQL | `57014`<br>`query_canceled` | `canceling statement due to statement timeout` |
| MongoDB | `50`<br>`MaxTimeMSExpired` | `Executor error during find command: … :: caused by :: operation exceeded time limit` |

The driver counts the time, not the server : -2 in .NET.  
The driver counts the time, not the server.  

Seen with : `SELECT pg_sleep(1)`

### Transaction is aborted : 25P02, 3930 { #aborted-transaction data-toc-label="Transaction is aborted" }

A statement after one which failed, in the same transaction. Look at the first error, not at this one. ROLLBACK, then start again. A SAVEPOINT keeps the rest.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| PostgreSQL | `25P02`<br>`in_failed_sql_transaction` | `current transaction is aborted, commands ignored until end of transaction block` |
| SQL Server | `3930` | `The current transaction cannot be committed and cannot support operations that write to the log file. Roll back the transaction.` |

The transaction goes on without the statement which failed.  

Seen with : `any statement after one which failed, before ROLLBACK`

### Read-only transaction : 1792, 25006, ORA-01456 { #read-only data-toc-label="Read-only transaction" }

A write in a transaction which may only read. Often a write which went to a replica : send it to the primary.

Trying again does not help. An API answers `500 Internal Server Error`.

| Database | Code | What it says |
|---|---|---|
| MySQL | `1792`<br>`ER_CANT_EXECUTE_IN_READ_ONLY_TRANSACTION`, SQLSTATE `25006` | `Cannot execute statement in a READ ONLY transaction.` |
| MariaDB | `1792`<br>`ER_CANT_EXECUTE_IN_READ_ONLY_TRANSACTION`, SQLSTATE `25006` | `Cannot execute statement in a READ ONLY transaction` |
| PostgreSQL | `25006`<br>`read_only_sql_transaction` | `cannot execute DELETE in a read-only transaction` |
| Oracle | `ORA-01456` | `may not perform insert, delete, update operation inside a READ ONLY transaction` |

Seen with : `DELETE FROM orders`
