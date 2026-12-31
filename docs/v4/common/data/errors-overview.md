| What happened | MySQL | MariaDB | PostgreSQL | SQL Server | Oracle | MongoDB |
|---|---|---|---|---|---|---|
| [Duplicate key](#duplicate-key) | `1062` | `1062` | `23505` | `2627` | `ORA-00001` | `11000` |
| [Foreign key, the parent is missing](#foreign-key-no-parent) | `1452` | `1452` | `23503` | `547` | `ORA-02291` | — |
| [Foreign key, the row still has children](#foreign-key-has-children) | `1451` | `1451` | `23503` | `547` | `ORA-02292` | — |
| [NULL not allowed](#not-null) | `1048` | `1048` | `23502` | `515` | `ORA-01400` | `121` |
| [No value for a required column](#no-default) | `1364` | `1364` | `23502` | `515` | `ORA-01400` | — |
| [Check constraint](#check) | `3819` | `4025` | `23514` | `547` | `ORA-02290` | `121` |
| [Text too long](#text-too-long) | `1406` | `1406` | `22001` | `2628` | `ORA-12899` | — |
| [Number out of range](#number-out-of-range) | `1264` | `1264` | `22003` | `220` | `ORA-01438` | — |
| [Text is not a number](#text-is-no-number) | `1366` | `1366` | `22P02` | `245` | `ORA-01722` | — |
| [Invalid date](#invalid-date) | `1292` | `1292` | `22008` | `241` | `ORA-01847` | — |
| [Division by zero](#division-by-zero) | `1365` | `1365` | `22012` | `8134` | `ORA-01476` | `2` |
| [Invalid UUID](#invalid-uuid) | `1411` | `1292` | `22P02` | `8169` | — | — |
| [Invalid JSON](#invalid-json) | `3140` | `4025` | `22P02` | `13609` | `ORA-40441` | — |
| [Value not in the ENUM](#not-in-enum) | `1265` | `1265` | `22P02` | — | — | — |
| [Syntax error](#syntax-error) | `1064` | `1064` | `42601` | `102` | `ORA-00900` | `2` |
| [Table does not exist](#unknown-table) | `1146` | `1146` | `42P01` | `208` | `ORA-00942` | — |
| [Column does not exist](#unknown-column) | `1054` | `1054` | `42703` | `207` | `ORA-00904` | — |
| [Function does not exist](#unknown-function) | `1305` | `1305` | `42883` | `4121` | `ORA-00904` | — |
| [Ambiguous column](#ambiguous-column) | `1052` | `1052` | `42702` | `209` | `ORA-00918` | — |
| [Column not in GROUP BY](#not-in-group-by) | `1055` | `1055` | `42803` | `8120` | `ORA-00979` | — |
| [Subquery returns more than one row](#subquery-many-rows) | `1242` | `1242` | `21000` | `512` | `ORA-01427` | — |
| [Column count does not match](#column-count) | `1136` | `1136` | `42601` | `110` | `ORA-00913` | — |
| [UNION with different columns](#union-columns) | `1222` | `1222` | `42601` | `205` | `ORA-01789` | — |
| [Table already exists](#table-exists) | `1050` | `1050` | `42P07` | `2714` | `ORA-00955` | `48` |
| [Column already exists](#column-exists) | `1060` | `1060` | `42701` | `2705` | `ORA-01430` | — |
| [Index already exists](#index-exists) | `1061` | `1061` | `42P07` | `1913` | `ORA-00955` | `86` |
| [Drop of a missing table](#drop-missing-table) | `1051` | `1051` | `42P01` | `3701` | `ORA-00942` | — |
| [Drop of a table which is in use](#drop-used-table) | `3730` | `1451` | `2BP01` | `3726` | `ORA-02449` | — |
| [Your own error](#own-error) | `1644` | `1644` | `P0001` | `50001` | `ORA-20001` | — |
| [Deadlock](#deadlock) | `1213` | `1213` | `40P01` | `1205` | `ORA-00060` | — |
| [Lock wait timeout](#lock-timeout) | `1205` | `1205` | `55P03` | `1222` | `ORA-00054` | — |
| [Row locked, NOWAIT](#locked-nowait) | `3572` | `1205` | `55P03` | `1222` | `ORA-00054` | — |
| [Could not serialize](#serialization) | — | `1020` | `40001` | `3960` | `ORA-08177` | `112` |
| [Statement timeout](#statement-timeout) | `3024` | `1969` | `57014` | — | — | `50` |
| [Transaction is aborted](#aborted-transaction) | — | — | `25P02` | `3930` | — | — |
| [Read-only transaction](#read-only) | `1792` | `1792` | `25006` | — | `ORA-01456` | — |
| [Login failed](#wrong-password) | `1045` | `1045` | `28P01` | `18456` | `ORA-01017` | `18` |
| [Permission denied for a table](#no-right-on-table) | `1142` | `1142` | `42501` | `229` | `ORA-00942` | — |
| [Access denied to a database](#no-right-on-database) | `1044` | `1044` | `42501` | `4060` | — | — |
| [Unknown database](#unknown-database) | `1049` | `1049` | `3D000` | `4060` | `ORA-12514` | — |
| [Too many connections](#too-many-connections) | `1040` | `1040` | `53300` | — | `ORA-02391` | — |
| [Connection lost](#connection-ended) | `2013` | `2013` | `57P01` | — | `DPY-4011` | — |
