### Class 03 : SQL statement not yet complete { #class-03 }

A statement is still running on this connection. Wait for its answer, or take another connection.

| Code | Status | What it means |
|---|---|---|
| <span id="03000"></span>`03000`<br>`sql_statement_not_yet_complete` | 400 | SQL statement not yet complete. |

### Class 08 : Connection exception { #class-08 }

The connection broke, or was never there. Open a new one : a pool does it. What an open transaction did is undone.

| Code | Status | What it means |
|---|---|---|
| <span id="08000"></span>`08000`<br>`connection_exception` | 503 | Connection exception. |
| <span id="08001"></span>`08001`<br>`sqlclient_unable_to_establish_sqlconnection` | 503 | The client can not reach the server : the host, the port, the firewall. |
| <span id="08003"></span>`08003`<br>`connection_does_not_exist` | 503 | Connection does not exist. |
| <span id="08004"></span>`08004`<br>`sqlserver_rejected_establishment_of_sqlconnection` | 503 | The server refused the connection : its log says why. |
| <span id="08006"></span>`08006`<br>`connection_failure` | 503 | The connection broke in the middle : the network, a proxy with a time limit, or a server which restarted. |
| <span id="08007"></span>`08007`<br>`transaction_resolution_unknown` | 503 | The connection broke during COMMIT : nobody knows whether it happened. Look for the row before you run it again. |
| <span id="08p01"></span>`08P01`<br>`protocol_violation` | 503 | The two sides do not speak the same protocol : often a pooler, or a port which is no PostgreSQL. |

### Class 09 : Triggered action exception { #class-09 }

A trigger failed. Look into its function.

| Code | Status | What it means |
|---|---|---|
| <span id="09000"></span>`09000`<br>`triggered_action_exception` | 500 | Triggered action exception. |

### Class 0A : Feature not supported { #class-0a }

PostgreSQL does not do this, or not here. The message names it.

| Code | Status | What it means |
|---|---|---|
| <span id="0a000"></span>`0A000`<br>`feature_not_supported` | 400 | Not supported. With "cached plan must not change result type" the table changed under a prepared statement : connect again. |

### Class 0B : Invalid transaction initiation { #class-0b }

A transaction can not start here.

| Code | Status | What it means |
|---|---|---|
| <span id="0b000"></span>`0B000`<br>`invalid_transaction_initiation` | 400 | Invalid transaction initiation. |

### Class 0F : Locator exception { #class-0f }

A reference to a large object is wrong.

| Code | Status | What it means |
|---|---|---|
| <span id="0f000"></span>`0F000`<br>`locator_exception` | 400 | Locator exception. |
| <span id="0f001"></span>`0F001`<br>`invalid_locator_specification` | 400 | Invalid locator specification. |

### Class 0L : Invalid grantor { #class-0l }

Who gives a right has to hold it, with GRANT OPTION.

| Code | Status | What it means |
|---|---|---|
| <span id="0l000"></span>`0L000`<br>`invalid_grantor` | 403 | Invalid grantor. |
| <span id="0lp01"></span>`0LP01`<br>`invalid_grant_operation` | 403 | You can not give a right you do not hold yourself. |

### Class 0P : Invalid role specification { #class-0p }

A role is named which can not be used here.

| Code | Status | What it means |
|---|---|---|
| <span id="0p000"></span>`0P000`<br>`invalid_role_specification` | 403 | Invalid role specification. |

### Class 0Z : Diagnostics exception { #class-0z }

GET STACKED DIAGNOSTICS works inside an EXCEPTION block only.

| Code | Status | What it means |
|---|---|---|
| <span id="0z000"></span>`0Z000`<br>`diagnostics_exception` | 400 | Diagnostics exception. |
| <span id="0z002"></span>`0Z002`<br>`stacked_diagnostics_accessed_without_active_handler` | 400 | Stacked diagnostics accessed without active handler. |

### Class 10 : XQuery error { #class-10 }

An argument of a regular expression of XQuery is wrong.

| Code | Status | What it means |
|---|---|---|
| <span id="10608"></span>`10608`<br>`invalid_argument_for_xquery` | 400 | Invalid argument for XQuery. |

### Class 20 : Case not found { #class-20 }

A CASE of PL/pgSQL has no branch for the value, and no ELSE.

| Code | Status | What it means |
|---|---|---|
| <span id="20000"></span>`20000`<br>`case_not_found` | 400 | Add the missing WHEN, or an ELSE. |

### Class 21 : Cardinality violation { #class-21 }

More rows than the place takes.

| Code | Status | What it means |
|---|---|---|
| <span id="21000"></span>`21000`<br>`cardinality_violation` | 500 | A subquery gave more than one row where one is wanted, or ON CONFLICT DO UPDATE met the same row twice : take the duplicates out of the list first. |

### Class 22 : Data exception { #class-22 }

A value is wrong for its type or its function : too long, too large, or no such value at all. Check the input before the statement.

| Code | Status | What it means |
|---|---|---|
| <span id="22000"></span>`22000`<br>`data_exception` | 400 | Data exception. |
| <span id="22001"></span>`22001`<br>`string_data_right_truncation` | 400 | The text is longer than its column. text has no length, varchar(n) counts characters. |
| <span id="22002"></span>`22002`<br>`null_value_no_indicator_parameter` | 400 | Null value no indicator parameter. |
| <span id="22003"></span>`22003`<br>`numeric_value_out_of_range` | 400 | The number is too large : an integer ends at 2,147,483,647. Change the column to bigint. |
| <span id="22004"></span>`22004`<br>`null_value_not_allowed` | 400 | NULL where none is allowed, often EXECUTE of a text which is NULL. |
| <span id="22005"></span>`22005`<br>`error_in_assignment` | 400 | A value can not be assigned to its variable. |
| <span id="22007"></span>`22007`<br>`invalid_datetime_format` | 400 | The text is no date. Send 2026-12-31. |
| <span id="22008"></span>`22008`<br>`datetime_field_overflow`, `datetime_value_out_of_range` | 400 | The day or the hour does not exist, such as 30 February, or month and day are the wrong way round : DateStyle. |
| <span id="22009"></span>`22009`<br>`invalid_time_zone_displacement_value` | 400 | The offset from UTC is wrong. |
| <span id="2200b"></span>`2200B`<br>`escape_character_conflict` | 400 | Escape character conflict. |
| <span id="2200c"></span>`2200C`<br>`invalid_use_of_escape_character` | 400 | Invalid use of escape character. |
| <span id="2200d"></span>`2200D`<br>`invalid_escape_octet` | 400 | Invalid escape octet. |
| <span id="2200f"></span>`2200F`<br>`zero_length_character_string` | 400 | Zero length character string. |
| <span id="2200g"></span>`2200G`<br>`most_specific_type_mismatch` | 400 | The types do not fit, often in a composite value. |
| <span id="2200h"></span>`2200H`<br>`sequence_generator_limit_exceeded` | 400 | The sequence is at its end : make it a bigint, and the column too. |
| <span id="2200l"></span>`2200L`<br>`not_an_xml_document` | 400 | Not an XML document. |
| <span id="2200m"></span>`2200M`<br>`invalid_xml_document` | 400 | The text is no XML document. |
| <span id="2200n"></span>`2200N`<br>`invalid_xml_content` | 400 | The text is no XML. |
| <span id="2200s"></span>`2200S`<br>`invalid_xml_comment` | 400 | Invalid XML comment. |
| <span id="2200t"></span>`2200T`<br>`invalid_xml_processing_instruction` | 400 | Invalid XML processing instruction. |
| <span id="22010"></span>`22010`<br>`invalid_indicator_parameter_value` | 400 | Invalid indicator parameter value. |
| <span id="22011"></span>`22011`<br>`substring_error` | 400 | The length of a substring is negative. |
| <span id="22012"></span>`22012`<br>`division_by_zero` | 400 | Divide by NULLIF(x, 0) : the answer is NULL then. |
| <span id="22013"></span>`22013`<br>`invalid_preceding_or_following_size` | 400 | Invalid preceding or following size. |
| <span id="22014"></span>`22014`<br>`invalid_argument_for_ntile_function` | 400 | Invalid argument for ntile function. |
| <span id="22015"></span>`22015`<br>`interval_field_overflow` | 400 | Interval field overflow. |
| <span id="22016"></span>`22016`<br>`invalid_argument_for_nth_value_function` | 400 | Invalid argument for nth value function. |
| <span id="22018"></span>`22018`<br>`invalid_character_value_for_cast` | 400 | Invalid character value for cast. |
| <span id="22019"></span>`22019`<br>`invalid_escape_character` | 400 | ESCAPE takes one character. |
| <span id="2201b"></span>`2201B`<br>`invalid_regular_expression` | 400 | The regular expression is wrong. Escape what a person typed. |
| <span id="2201e"></span>`2201E`<br>`invalid_argument_for_logarithm` | 400 | A logarithm of zero or less. |
| <span id="2201f"></span>`2201F`<br>`invalid_argument_for_power_function` | 400 | Invalid argument for power function. |
| <span id="2201g"></span>`2201G`<br>`invalid_argument_for_width_bucket_function` | 400 | Invalid argument for width bucket function. |
| <span id="2201w"></span>`2201W`<br>`invalid_row_count_in_limit_clause` | 400 | LIMIT has to be zero or more. |
| <span id="2201x"></span>`2201X`<br>`invalid_row_count_in_result_offset_clause` | 400 | OFFSET has to be zero or more. |
| <span id="22021"></span>`22021`<br>`character_not_in_repertoire` | 400 | The bytes are no text of this encoding. 0x00 is allowed in no text of PostgreSQL : take it out first. |
| <span id="22022"></span>`22022`<br>`indicator_overflow` | 400 | Indicator overflow. |
| <span id="22023"></span>`22023`<br>`invalid_parameter_value` | 400 | An argument has a value which is not allowed. role "…" does not exist means the token names a role which is not there. |
| <span id="22024"></span>`22024`<br>`unterminated_c_string` | 400 | Unterminated c string. |
| <span id="22025"></span>`22025`<br>`invalid_escape_sequence` | 400 | A LIKE pattern ends with a backslash. |
| <span id="22026"></span>`22026`<br>`string_data_length_mismatch` | 400 | The bits or the text do not have the exact length. |
| <span id="22027"></span>`22027`<br>`trim_error` | 400 | Trim error. |
| <span id="2202e"></span>`2202E`<br>`array_element_error`, `array_subscript_error` | 400 | The lists of an array have different lengths, or a place of an array is wrong. |
| <span id="2202g"></span>`2202G`<br>`invalid_tablesample_repeat` | 400 | Invalid tablesample repeat. |
| <span id="2202h"></span>`2202H`<br>`invalid_tablesample_argument` | 400 | Invalid tablesample argument. |
| <span id="22030"></span>`22030`<br>`duplicate_json_object_key_value` | 400 | The same key stands twice in the JSON object. |
| <span id="22031"></span>`22031`<br>`invalid_argument_for_sql_json_datetime_function` | 400 | Invalid argument for SQL/JSON datetime function. |
| <span id="22032"></span>`22032`<br>`invalid_json_text` | 400 | The text is no JSON. |
| <span id="22033"></span>`22033`<br>`invalid_sql_json_subscript` | 400 | A place in a JSON path is no number. |
| <span id="22034"></span>`22034`<br>`more_than_one_sql_json_item` | 400 | More than one SQL/JSON item. |
| <span id="22035"></span>`22035`<br>`no_sql_json_item` | 400 | The JSON path found nothing. |
| <span id="22036"></span>`22036`<br>`non_numeric_sql_json_item` | 400 | Non numeric SQL/JSON item. |
| <span id="22037"></span>`22037`<br>`non_unique_keys_in_a_json_object` | 400 | Non unique keys in a JSON object. |
| <span id="22038"></span>`22038`<br>`singleton_sql_json_item_required` | 400 | Singleton SQL/JSON item required. |
| <span id="22039"></span>`22039`<br>`sql_json_array_not_found` | 400 | SQL/JSON array not found. |
| <span id="2203a"></span>`2203A`<br>`sql_json_member_not_found` | 400 | SQL/JSON member not found. |
| <span id="2203b"></span>`2203B`<br>`sql_json_number_not_found` | 400 | SQL/JSON number not found. |
| <span id="2203c"></span>`2203C`<br>`sql_json_object_not_found` | 400 | SQL/JSON object not found. |
| <span id="2203d"></span>`2203D`<br>`too_many_json_array_elements` | 400 | Too many JSON array elements. |
| <span id="2203e"></span>`2203E`<br>`too_many_json_object_members` | 400 | Too many JSON object members. |
| <span id="2203f"></span>`2203F`<br>`sql_json_scalar_required` | 400 | SQL/JSON scalar required. |
| <span id="2203g"></span>`2203G`<br>`sql_json_item_cannot_be_cast_to_target_type` | 400 | SQL/JSON item cannot be cast to target type. |
| <span id="22p01"></span>`22P01`<br>`floating_point_exception` | 400 | Floating point exception. |
| <span id="22p02"></span>`22P02`<br>`invalid_text_representation` | 400 | A text which can not become the type of the column : "undefined" for a uuid, an empty text for a number, a value which is not in the enum. |
| <span id="22p03"></span>`22P03`<br>`invalid_binary_representation` | 400 | A value sent in binary does not fit the type : the driver thinks the parameter is of another type. |
| <span id="22p04"></span>`22P04`<br>`bad_copy_file_format` | 400 | A line of COPY has too few or too many columns, or another separator. |
| <span id="22p05"></span>`22P05`<br>`untranslatable_character` | 400 | A character has no place in the encoding of the client. Use UTF8 on both sides. |
| <span id="22p06"></span>`22P06`<br>`nonstandard_use_of_escape_character` | 400 | Nonstandard use of escape character. |
| <span id="22p07"></span>`22P07`<br>`datum_version_mismatch` | 400 | Datum version mismatch. |

### Class 23 : Integrity constraint violation { #class-23 }

A constraint of the table says no. The error names it : constraint_name.

| Code | Status | What it means |
|---|---|---|
| <span id="23000"></span>`23000`<br>`integrity_constraint_violation` | 400 | A constraint of the table. |
| <span id="23001"></span>`23001`<br>`restrict_violation` | 400 | The row is still pointed at, and the key says RESTRICT. |
| <span id="23502"></span>`23502`<br>`not_null_violation` | 400 | A column takes no NULL : send the value, or give the column a default. |
| <span id="23503"></span>`23503`<br>`foreign_key_violation` | 409 | The row it points at is not there, or a row which is deleted still has children. |
| <span id="23505"></span>`23505`<br>`unique_violation` | 409 | The value is taken. INSERT … ON CONFLICT updates the row in its place. When it is an id which the database counts itself, the sequence is behind : setval(). |
| <span id="23514"></span>`23514`<br>`check_violation` | 400 | A CHECK says no. The name of the constraint says which. |
| <span id="23p01"></span>`23P01`<br>`exclusion_violation` | 400 | Two rows overlap, such as two bookings of one room. |

### Class 24 : Invalid cursor state { #class-24 }

The cursor is not open, or stands before the first row.

| Code | Status | What it means |
|---|---|---|
| <span id="24000"></span>`24000`<br>`invalid_cursor_state` | 400 | Invalid cursor state. |

### Class 25 : Invalid transaction state { #class-25 }

The statement does not fit the state of the transaction. After an error only ROLLBACK works.

| Code | Status | What it means |
|---|---|---|
| <span id="25000"></span>`25000`<br>`invalid_transaction_state` | 500 | Invalid transaction state. |
| <span id="25001"></span>`25001`<br>`active_sql_transaction` | 500 | The statement can not run inside a transaction : CREATE INDEX CONCURRENTLY, VACUUM, CREATE DATABASE. Take it out of the BEGIN of your migration tool. |
| <span id="25002"></span>`25002`<br>`branch_transaction_already_active` | 500 | Branch transaction already active. |
| <span id="25003"></span>`25003`<br>`inappropriate_access_mode_for_branch_transaction` | 500 | Inappropriate access mode for branch transaction. |
| <span id="25004"></span>`25004`<br>`inappropriate_isolation_level_for_branch_transaction` | 500 | Inappropriate isolation level for branch transaction. |
| <span id="25005"></span>`25005`<br>`no_active_sql_transaction_for_branch_transaction` | 500 | No active SQL transaction for branch transaction. |
| <span id="25006"></span>`25006`<br>`read_only_sql_transaction` | 405 | A write in a read-only transaction. Often it went to a replica. |
| <span id="25007"></span>`25007`<br>`schema_and_data_statement_mixing_not_supported` | 500 | Schema and data statement mixing not supported. |
| <span id="25008"></span>`25008`<br>`held_cursor_requires_same_isolation_level` | 500 | Held cursor requires same isolation level. |
| <span id="25p01"></span>`25P01`<br>`no_active_sql_transaction` | 500 | COMMIT or ROLLBACK without a BEGIN, or a statement which needs a transaction. |
| <span id="25p02"></span>`25P02`<br>`in_failed_sql_transaction` | 500 | An earlier statement failed : look at that error. ROLLBACK, then start again. |
| <span id="25p03"></span>`25P03`<br>`idle_in_transaction_session_timeout` | 500 | The transaction stood open without work for longer than idle_in_transaction_session_timeout. Something waited between BEGIN and COMMIT. |
| <span id="25p04"></span>`25P04`<br>`transaction_timeout` | 500 | The transaction ran longer than transaction_timeout. |

### Class 26 : Invalid SQL statement name { #class-26 }

A prepared statement is not there on this connection.

| Code | Status | What it means |
|---|---|---|
| <span id="26000"></span>`26000`<br>`invalid_sql_statement_name`, `undefined_pstatement` | 400 | The prepared statement is not on this connection : a pooler in transaction mode gives another one each time. Turn prepared statements off in the driver. |

### Class 27 : Triggered data change violation { #class-27 }

A trigger changed the row which its own statement is changing. Use an AFTER trigger.

| Code | Status | What it means |
|---|---|---|
| <span id="27000"></span>`27000`<br>`triggered_data_change_violation` | 400 | Triggered data change violation. |

### Class 28 : Invalid authorization specification { #class-28 }

The login is refused.

| Code | Status | What it means |
|---|---|---|
| <span id="28000"></span>`28000`<br>`invalid_authorization_specification` | 403 | No line of pg_hba.conf lets this user in from this address, or the role may not log in : ALTER ROLE … LOGIN. |
| <span id="28p01"></span>`28P01`<br>`invalid_password` | 403 | The password is wrong, or the user does not exist : the message is the same. In a URL the password has to be percent-encoded. |

### Class 2B : Dependent objects still exist { #class-2b }

Something else hangs on it.

| Code | Status | What it means |
|---|---|---|
| <span id="2b000"></span>`2B000`<br>`dependent_privilege_descriptors_still_exist` | 400 | Dependent privilege descriptors still exist. |
| <span id="2bp01"></span>`2BP01`<br>`dependent_objects_still_exist` | 400 | A foreign key, a view or a function still uses it. DROP … CASCADE drops those too : read the list in the message first. |

### Class 2D : Invalid transaction termination { #class-2d }

COMMIT or ROLLBACK where it can not stand, such as in a function called by a SELECT.

| Code | Status | What it means |
|---|---|---|
| <span id="2d000"></span>`2D000`<br>`invalid_transaction_termination` | 500 | COMMIT works in a procedure started by CALL, not in a function. |

### Class 2F : SQL routine exception { #class-2f }

A function did what it may not do.

| Code | Status | What it means |
|---|---|---|
| <span id="2f000"></span>`2F000`<br>`sql_routine_exception` | 400 | SQL routine exception. |
| <span id="2f002"></span>`2F002`<br>`modifying_sql_data_not_permitted` | 400 | Modifying SQL data not permitted. |
| <span id="2f003"></span>`2F003`<br>`prohibited_sql_statement_attempted` | 400 | Prohibited SQL statement attempted. |
| <span id="2f004"></span>`2F004`<br>`reading_sql_data_not_permitted` | 400 | Reading SQL data not permitted. |
| <span id="2f005"></span>`2F005`<br>`function_executed_no_return_statement` | 400 | Function executed no return statement. |

### Class 34 : Invalid cursor name { #class-34 }

There is no cursor of this name : it closes with its transaction.

| Code | Status | What it means |
|---|---|---|
| <span id="34000"></span>`34000`<br>`invalid_cursor_name`, `undefined_cursor` | 400 | A cursor ends with its transaction, unless it is WITH HOLD. |

### Class 38 : External routine exception { #class-38 }

Code of a function in another language failed.

| Code | Status | What it means |
|---|---|---|
| <span id="38000"></span>`38000`<br>`external_routine_exception` | 500 | External routine exception. |
| <span id="38001"></span>`38001`<br>`containing_sql_not_permitted` | 500 | Containing SQL not permitted. |
| <span id="38002"></span>`38002`<br>`modifying_sql_data_not_permitted` | 500 | Modifying SQL data not permitted. |
| <span id="38003"></span>`38003`<br>`prohibited_sql_statement_attempted` | 500 | Prohibited SQL statement attempted. |
| <span id="38004"></span>`38004`<br>`reading_sql_data_not_permitted` | 500 | Reading SQL data not permitted. |

### Class 39 : External routine invocation exception { #class-39 }

A function in another language was called, or answered, in the wrong way.

| Code | Status | What it means |
|---|---|---|
| <span id="39000"></span>`39000`<br>`external_routine_invocation_exception` | 500 | External routine invocation exception. |
| <span id="39001"></span>`39001`<br>`invalid_sqlstate_returned` | 500 | Invalid SQLSTATE returned. |
| <span id="39004"></span>`39004`<br>`null_value_not_allowed` | 500 | Null value not allowed. |
| <span id="39p01"></span>`39P01`<br>`trigger_protocol_violated` | 500 | Trigger protocol violated. |
| <span id="39p02"></span>`39P02`<br>`srf_protocol_violated` | 500 | Set-returning function protocol violated. |
| <span id="39p03"></span>`39P03`<br>`event_trigger_protocol_violated` | 500 | Event trigger protocol violated. |

### Class 3B : Savepoint exception { #class-3b }

There is no savepoint of this name in the transaction.

| Code | Status | What it means |
|---|---|---|
| <span id="3b000"></span>`3B000`<br>`savepoint_exception` | 500 | Savepoint exception. |
| <span id="3b001"></span>`3B001`<br>`invalid_savepoint_specification` | 500 | The savepoint is gone, or was never set. |

### Class 3D : Invalid catalog name { #class-3d }

There is no such database.

| Code | Status | What it means |
|---|---|---|
| <span id="3d000"></span>`3D000`<br>`invalid_catalog_name`, `undefined_database` | 400 | The database in the connection string does not exist. Without a name, PostgreSQL looks for one named like the user. |

### Class 3F : Invalid schema name { #class-3f }

There is no such schema.

| Code | Status | What it means |
|---|---|---|
| <span id="3f000"></span>`3F000`<br>`invalid_schema_name`, `undefined_schema` | 400 | The schema does not exist, or search_path is empty. |

### Class 40 : Transaction rollback { #class-40 }

PostgreSQL undid the transaction because of another one. Run the whole transaction again.

| Code | Status | What it means |
|---|---|---|
| <span id="40000"></span>`40000`<br>`transaction_rollback` | 500 | Transaction rollback. |
| <span id="40001"></span>`40001`<br>`serialization_failure` | 500 | Another transaction changed what this one read. Run all of it again, the reads too. |
| <span id="40002"></span>`40002`<br>`transaction_integrity_constraint_violation` | 500 | Transaction integrity constraint violation. |
| <span id="40003"></span>`40003`<br>`statement_completion_unknown` | 500 | Nobody knows whether the statement was carried out. |
| <span id="40p01"></span>`40P01`<br>`deadlock_detected` | 500 | Two transactions waited for each other, and this one was ended. Run it again, and touch the rows in the same order everywhere. |

### Class 42 : Syntax error or access rule violation { #class-42 }

The statement is wrong, names something which is not there, or may not be run by this user.

| Code | Status | What it means |
|---|---|---|
| <span id="42000"></span>`42000`<br>`syntax_error_or_access_rule_violation` | 400 | Syntax error or access rule violation. |
| <span id="42501"></span>`42501`<br>`insufficient_privilege` | 403, visitor 401 | The user has no right on it : GRANT, also USAGE on the schema. Or a policy of row level security let nothing in. |
| <span id="42601"></span>`42601`<br>`syntax_error` | 400 | The statement is written wrong : the message names the word, the mistake is there or just before. |
| <span id="42602"></span>`42602`<br>`invalid_name` | 400 | The name is not allowed. |
| <span id="42611"></span>`42611`<br>`invalid_column_definition` | 400 | The column is defined wrong. |
| <span id="42622"></span>`42622`<br>`name_too_long` | 400 | A name has more than 63 bytes. |
| <span id="42701"></span>`42701`<br>`duplicate_column` | 400 | The column is there already : ADD COLUMN IF NOT EXISTS. |
| <span id="42702"></span>`42702`<br>`ambiguous_column` | 400 | Two tables have a column of this name : write the table before it. In a function, a variable can have the name too. |
| <span id="42703"></span>`42703`<br>`undefined_column` | 400 | There is no such column. "Text" in double quotes is a name too, use single quotes for a value. Names with capital letters need the double quotes. |
| <span id="42704"></span>`42704`<br>`undefined_object` | 400 | The type, the role, the extension or the setting is not there. For a type of an extension : CREATE EXTENSION, and its schema in search_path. |
| <span id="42710"></span>`42710`<br>`duplicate_object` | 400 | It is there already. |
| <span id="42712"></span>`42712`<br>`duplicate_alias` | 400 | Two tables of the query have the same alias. |
| <span id="42723"></span>`42723`<br>`duplicate_function` | 400 | A function with these arguments is there already : CREATE OR REPLACE. |
| <span id="42725"></span>`42725`<br>`ambiguous_function` | 400 | Several functions fit : cast the arguments. |
| <span id="42803"></span>`42803`<br>`grouping_error` | 400 | A column stands beside an aggregate, and not in GROUP BY. |
| <span id="42804"></span>`42804`<br>`datatype_mismatch` | 400 | The types do not fit : cast one side, or look at the order of the columns in the INSERT. |
| <span id="42809"></span>`42809`<br>`wrong_object_type` | 400 | It is something else : a view where a table is wanted, or a procedure where a function is. |
| <span id="42830"></span>`42830`<br>`invalid_foreign_key` | 400 | The foreign key points at columns which have no unique constraint. |
| <span id="42846"></span>`42846`<br>`cannot_coerce` | 400 | There is no cast from one type to the other. |
| <span id="42883"></span>`42883`<br>`undefined_function` | 404 | No function or operator takes these types. Often a text is compared with a number : cast it. For a function of an extension : CREATE EXTENSION. |
| <span id="428c9"></span>`428C9`<br>`generated_always` | 400 | The column is GENERATED ALWAYS : leave it out of the INSERT, or write OVERRIDING SYSTEM VALUE. |
| <span id="42939"></span>`42939`<br>`reserved_name` | 400 | The name is kept for the system : names which start with pg_. |
| <span id="42p01"></span>`42P01`<br>`undefined_table` | 404 | There is no such table in the schemas of search_path. A table made with "Capital" letters needs the double quotes. |
| <span id="42p02"></span>`42P02`<br>`undefined_parameter` | 400 | The statement names a parameter, $1, for which nothing was sent. |
| <span id="42p03"></span>`42P03`<br>`duplicate_cursor` | 400 | The cursor is open already. |
| <span id="42p04"></span>`42P04`<br>`duplicate_database` | 400 | The database is there already. |
| <span id="42p05"></span>`42P05`<br>`duplicate_prepared_statement` | 400 | The prepared statement is there already : the sign of a pooler in transaction mode. Turn prepared statements off in the driver. |
| <span id="42p06"></span>`42P06`<br>`duplicate_schema` | 400 | The schema is there already : CREATE SCHEMA IF NOT EXISTS. |
| <span id="42p07"></span>`42P07`<br>`duplicate_table` | 400 | The table, the index or the view is there already : they share their names within a schema. |
| <span id="42p08"></span>`42P08`<br>`ambiguous_parameter` | 400 | PostgreSQL can not tell the type of a parameter : write $1::text. |
| <span id="42p09"></span>`42P09`<br>`ambiguous_alias` | 400 | Ambiguous alias. |
| <span id="42p10"></span>`42P10`<br>`invalid_column_reference` | 400 | ON CONFLICT names columns which have no unique constraint, or ORDER BY does not fit DISTINCT. |
| <span id="42p11"></span>`42P11`<br>`invalid_cursor_definition` | 400 | Invalid cursor definition. |
| <span id="42p12"></span>`42P12`<br>`invalid_database_definition` | 400 | Invalid database definition. |
| <span id="42p13"></span>`42P13`<br>`invalid_function_definition` | 400 | The function is defined wrong, or CREATE OR REPLACE would change what it returns : drop it first. |
| <span id="42p14"></span>`42P14`<br>`invalid_prepared_statement_definition` | 400 | Invalid prepared statement definition. |
| <span id="42p15"></span>`42P15`<br>`invalid_schema_definition` | 400 | Invalid schema definition. |
| <span id="42p16"></span>`42P16`<br>`invalid_table_definition` | 400 | A table is defined wrong, or a view would lose a column. |
| <span id="42p17"></span>`42P17`<br>`invalid_object_definition` | 500 | A policy reads its own table and never ends, or an index uses a function which is not IMMUTABLE. |
| <span id="42p18"></span>`42P18`<br>`indeterminate_datatype` | 400 | PostgreSQL can not tell the type of a parameter : write $1::text. |
| <span id="42p19"></span>`42P19`<br>`invalid_recursion` | 400 | WITH RECURSIVE is written wrong. |
| <span id="42p20"></span>`42P20`<br>`windowing_error` | 400 | A window function stands where it can not. |
| <span id="42p21"></span>`42P21`<br>`collation_mismatch` | 400 | Collation mismatch. |
| <span id="42p22"></span>`42P22`<br>`indeterminate_collation` | 400 | Two texts of different collations are compared : name one with COLLATE. |

### Class 44 : WITH CHECK OPTION violation { #class-44 }

The row would not be seen through the view it is written through.

| Code | Status | What it means |
|---|---|---|
| <span id="44000"></span>`44000`<br>`with_check_option_violation` | 400 | The new row does not meet the WHERE of the view. |

### Class 53 : Insufficient resources { #class-53 }

The server is full : disk, memory or connections.

| Code | Status | What it means |
|---|---|---|
| <span id="53000"></span>`53000`<br>`insufficient_resources` | 503 | Insufficient resources. |
| <span id="53100"></span>`53100`<br>`disk_full` | 503 | The disk is full. Do not delete files of the WAL by hand : look for an old replication slot. |
| <span id="53200"></span>`53200`<br>`out_of_memory` | 503 | The memory is used up : work_mem times the connections. |
| <span id="53300"></span>`53300`<br>`too_many_connections` | 503 | All connections are taken. Use a pool, or a pooler before the server. Raising max_connections costs memory. |
| <span id="53400"></span>`53400`<br>`configuration_limit_exceeded` | 500 | A limit of the configuration, such as temp_file_limit. |

### Class 54 : Program limit exceeded { #class-54 }

A limit built into PostgreSQL. Write a smaller statement.

| Code | Status | What it means |
|---|---|---|
| <span id="54000"></span>`54000`<br>`program_limit_exceeded` | 500 | A limit, such as a value of an index over 2,704 bytes : make an index on its hash. |
| <span id="54001"></span>`54001`<br>`statement_too_complex` | 500 | The statement is nested too deep : often a function which calls itself. |
| <span id="54011"></span>`54011`<br>`too_many_columns` | 500 | A table has 1,600 columns at most. |
| <span id="54023"></span>`54023`<br>`too_many_arguments` | 500 | A function takes 100 arguments at most. A statement of a driver takes 65,535 parameters. |

### Class 55 : Object not in prerequisite state { #class-55 }

The object is in use, or not in the state the statement needs.

| Code | Status | What it means |
|---|---|---|
| <span id="55000"></span>`55000`<br>`object_not_in_prerequisite_state` | 500 | The object is not ready : currval() before nextval(), or a materialized view which was never filled. |
| <span id="55006"></span>`55006`<br>`object_in_use` | 500 | It is in use : DROP DATABASE … WITH (FORCE) ends the connections to it. |
| <span id="55p02"></span>`55P02`<br>`cant_change_runtime_param` | 500 | The setting needs a restart of the server. |
| <span id="55p03"></span>`55P03`<br>`lock_not_available` | 500 | Another transaction holds the lock, and lock_timeout or NOWAIT did not wait. |
| <span id="55p04"></span>`55P04`<br>`unsafe_new_enum_value_usage` | 500 | A new value of an enum can be used after COMMIT only. |

### Class 57 : Operator intervention { #class-57 }

Somebody, or a time limit, stopped the statement or the server.

| Code | Status | What it means |
|---|---|---|
| <span id="57000"></span>`57000`<br>`operator_intervention` | 500 | Operator intervention. |
| <span id="57014"></span>`57014`<br>`query_canceled` | 500 | statement_timeout ended the query, or somebody did. Look at its plan : an index is missing. |
| <span id="57p01"></span>`57P01`<br>`admin_shutdown` | 503 | An administrator ended the connection, or the server is stopping. Connect again. |
| <span id="57p02"></span>`57P02`<br>`crash_shutdown` | 500 | Another process of the server crashed, and all connections were ended. Look into the log. |
| <span id="57p03"></span>`57P03`<br>`cannot_connect_now` | 500 | The server is starting, or still recovering. Wait some seconds. |
| <span id="57p04"></span>`57P04`<br>`database_dropped` | 500 | The database was dropped. |
| <span id="57p05"></span>`57P05`<br>`idle_session_timeout` | 500 | The connection stood idle for longer than idle_session_timeout. |

### Class 58 : System error { #class-58 }

The disk or the system below PostgreSQL failed. Look into the log of the server.

| Code | Status | What it means |
|---|---|---|
| <span id="58000"></span>`58000`<br>`system_error` | 500 | System error. |
| <span id="58030"></span>`58030`<br>`io_error` | 500 | Reading or writing a file failed : check the disk. |
| <span id="58p01"></span>`58P01`<br>`undefined_file` | 500 | A file is not there : often the library of an extension which was not installed on this server. |
| <span id="58p02"></span>`58P02`<br>`duplicate_file` | 500 | Duplicate file. |
| <span id="58p03"></span>`58P03`<br>`file_name_too_long` | 500 | File name too long. |

### Class F0 : Configuration file error { #class-f0 }

A mistake in a file of the configuration.

| Code | Status | What it means |
|---|---|---|
| <span id="f0000"></span>`F0000`<br>`config_file_error` | 500 | Config file error. |
| <span id="f0001"></span>`F0001`<br>`lock_file_exists` | 500 | Lock file exists. |

### Class HV : Foreign data wrapper error { #class-hv }

The other database behind a foreign table failed. Try the connection of the foreign server by itself.

| Code | Status | What it means |
|---|---|---|
| <span id="hv000"></span>`HV000`<br>`fdw_error` | 500 | Error. |
| <span id="hv001"></span>`HV001`<br>`fdw_out_of_memory` | 500 | Out of memory. |
| <span id="hv002"></span>`HV002`<br>`fdw_dynamic_parameter_value_needed` | 500 | Dynamic parameter value needed. |
| <span id="hv004"></span>`HV004`<br>`fdw_invalid_data_type` | 500 | Invalid data type. |
| <span id="hv005"></span>`HV005`<br>`fdw_column_name_not_found` | 500 | Column name not found. |
| <span id="hv006"></span>`HV006`<br>`fdw_invalid_data_type_descriptors` | 500 | Invalid data type descriptors. |
| <span id="hv007"></span>`HV007`<br>`fdw_invalid_column_name` | 500 | Invalid column name. |
| <span id="hv008"></span>`HV008`<br>`fdw_invalid_column_number` | 500 | Invalid column number. |
| <span id="hv009"></span>`HV009`<br>`fdw_invalid_use_of_null_pointer` | 500 | Invalid use of null pointer. |
| <span id="hv00a"></span>`HV00A`<br>`fdw_invalid_string_format` | 500 | Invalid string format. |
| <span id="hv00b"></span>`HV00B`<br>`fdw_invalid_handle` | 500 | Invalid handle. |
| <span id="hv00c"></span>`HV00C`<br>`fdw_invalid_option_index` | 500 | Invalid option index. |
| <span id="hv00d"></span>`HV00D`<br>`fdw_invalid_option_name` | 500 | Invalid option name. |
| <span id="hv00j"></span>`HV00J`<br>`fdw_option_name_not_found` | 500 | Option name not found. |
| <span id="hv00k"></span>`HV00K`<br>`fdw_reply_handle` | 500 | Reply handle. |
| <span id="hv00l"></span>`HV00L`<br>`fdw_unable_to_create_execution` | 500 | Unable to create execution. |
| <span id="hv00m"></span>`HV00M`<br>`fdw_unable_to_create_reply` | 500 | Unable to create reply. |
| <span id="hv00n"></span>`HV00N`<br>`fdw_unable_to_establish_connection` | 500 | Unable to establish connection. |
| <span id="hv00p"></span>`HV00P`<br>`fdw_no_schemas` | 500 | No schemas. |
| <span id="hv00q"></span>`HV00Q`<br>`fdw_schema_not_found` | 500 | Schema not found. |
| <span id="hv00r"></span>`HV00R`<br>`fdw_table_not_found` | 500 | Table not found. |
| <span id="hv010"></span>`HV010`<br>`fdw_function_sequence_error` | 500 | Function sequence error. |
| <span id="hv014"></span>`HV014`<br>`fdw_too_many_handles` | 500 | Too many handles. |
| <span id="hv021"></span>`HV021`<br>`fdw_inconsistent_descriptor_information` | 500 | Inconsistent descriptor information. |
| <span id="hv024"></span>`HV024`<br>`fdw_invalid_attribute_value` | 500 | Invalid attribute value. |
| <span id="hv090"></span>`HV090`<br>`fdw_invalid_string_length_or_buffer_length` | 500 | Invalid string length or buffer length. |
| <span id="hv091"></span>`HV091`<br>`fdw_invalid_descriptor_field_identifier` | 500 | Invalid descriptor field identifier. |

### Class P0 : PL/pgSQL error { #class-p0 }

Raised by a function written in PL/pgSQL.

| Code | Status | What it means |
|---|---|---|
| <span id="p0000"></span>`P0000`<br>`plpgsql_error` | 500 | Plpgsql error. |
| <span id="p0001"></span>`P0001`<br>`raise_exception` | 400 | RAISE EXCEPTION in a function or a trigger : the text is written by your own team. |
| <span id="p0002"></span>`P0002`<br>`no_data_found` | 500 | SELECT INTO STRICT found no row. |
| <span id="p0003"></span>`P0003`<br>`too_many_rows` | 500 | SELECT INTO STRICT found more than one row. |
| <span id="p0004"></span>`P0004`<br>`assert_failure` | 500 | An ASSERT was not true. |

### Class XX : Internal error { #class-xx }

A bug or a broken file. Look into the log, check the disk, and take a backup before anything else.

| Code | Status | What it means |
|---|---|---|
| <span id="xx000"></span>`XX000`<br>`internal_error` | 500 | An internal error, or one of an extension : the message says more than the code. Poolers answer it too, such as « Tenant or user not found » of Supabase. |
| <span id="xx001"></span>`XX001`<br>`data_corrupted` | 500 | A page of a table can not be read. Stop writing, copy the files, then restore from a backup. |
| <span id="xx002"></span>`XX002`<br>`index_corrupted` | 500 | An index is broken : REINDEX it, and check the memory and the disk. |
