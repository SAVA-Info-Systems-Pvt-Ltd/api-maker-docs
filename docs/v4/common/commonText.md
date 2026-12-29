--8<-- [start:headerAll]
headers: {
    "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    "x-am-response-object-type": "make_flat", // no_action | make_flat
    "x-am-meta": "true", // true, false : answered in the admin panel only
    "x-am-internationalization": "USER_I18N_ID",
    "x-am-run-in-sandbox": "2",
    "x-am-content-type-response": "text/xml", // application/json | text/xml | text/yaml | text/plain | text/html | application/octet-stream
    "x-am-cache-control": "reset_cache", // no_action | reset_cache
    "x-am-get-encrypted-data": "get_only_encryption", // no_encryption | get_only_encryption | get_data_and_encryption
    "x-am-sandbox-timeout": "13000",
    "x-no-compression": "true", // true | false
    "x-am-encrypted-payload": "true", // user will send 'true', when payload is encrypted for transfer
    // Multi-tenant : the tenant of the request, each instance finds it in its own tenants table
    "x-am-tenant-username": "TENANT_USERNAME", // ex: acme
    // Authorization headers
    "x-am-authorization": "AUTHORIZATION_TOKEN",
    "x-am-user-authorization": "API_USER_TOKEN",
    "x-aws-authorization": "AWS_TOKEN",
    "x-google-authorization": "GOOGLE_TOKEN",
    "x-azure-authorization": "AZURE_TOKEN",
},
--8<-- [end:headerAll]

--8<-- [start:headerShort]
headers: {
    "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
},
--8<-- [end:headerShort]

--8<-- [start:insColDbReal]
instance: "mysql_8", database: "inventory", collection: "customers",
--8<-- [end:insColDbReal]

--8<-- [start:insColDbRealMongoDB]
instance: "mongodb", database: "inventory", collection: "customers",
--8<-- [end:insColDbRealMongoDB]

--8<-- [start:insColDbStructure]
instance: "INSTANCE_NAME", database: 'DB_NAME', collection: "COLLECTION_NAME",
--8<-- [end:insColDbStructure]

--8<-- [start:insColDbMultiTenant]
instance: "crm::acme", database: "crm", collection: "customers",
--8<-- [end:insColDbMultiTenant]

--8<-- [start:multiTenantExample]
- `instance: "crm::acme"` works on the database of the tenant `acme` of the [multi-tenant](/v4/docs/features/multi-tenant.html) instance `crm`.
- With `instance: "crm"`, the call works on the database of the tenant of the request: a custom API called with the [x-am-tenant-username](/v4/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header passes it on to the APIs it calls. A request without a tenant works on the structure database.
--8<-- [end:multiTenantExample]

--8<-- [start:deepWithoutInsideDeep]
deep: [
    {
        s_key: "SOURCE_COLLECTION_COLUMN_NAME",
        t_instance: "TARGET_INSTANCE_NAME",
        t_db: "TARGET_DATABASE_NAME",
        t_col: "TARGET_COLLECTION_NAME",
        t_key: "TARGET_COLLECTION_COLUMN_NAME",
        find: {
            "COLUMN_NAME": "COLUMN_VALUE"
        },
        isMultiple: true,
        limit: 10,
        select: "COMMA_SEPARATED_COLUMN_NAMES",
        skip: 2,
        sort: "COLUMN_NAME",
    }
],
--8<-- [end:deepWithoutInsideDeep]

--8<-- [start:deepShort]
deep: [
    {
        s_key: "customer_id",
        t_instance: "mysql",
        t_db: "inventory",
        t_col: "products",
        t_key: "owner_id",
    }
],
--8<-- [end:deepShort]

--8<-- [start:queryParamsWithPartialDeep]
queryParams: {
    select: "first_name,last_name",
    limit: 10,
    sort: "customer_id",
    find: {
        "first_name": "John"
    },
    skip: 1,
    getTotalCount: true,
    deep: [{
        s_key: "customer_id",
        t_key: "owner_id",
        t_col: "products",
        select: "name, description, price"
    }]
},
--8<-- [end:queryParamsWithPartialDeep]

--8<-- [start:queryParamsWithFullDeep]
queryParams: {
    find: {
        "COLUMN_NAME": "COLUMN_VALUE"
    },
    skip: 1,
    limit: 5,
    sort: "COLUMN_NAME",
    select: "COMMA_SEPARATED_COLUMN_NAMES",
    getTotalCount: true,
    deep: [
        {
            s_key: "SOURCE_COLLECTION_COLUMN_NAME",
            t_instance: "TARGET_INSTANCE_NAME",
            t_db: "TARGET_DATABASE_NAME",
            t_col: "TARGET_COLLECTION_NAME",
            t_key: "TARGET_COLLECTION_COLUMN_NAME",
            find: {
                "COLUMN_NAME": "COLUMN_VALUE"
            },
            isMultiple: true,
            limit: 10,
            select: "COMMA_SEPARATED_COLUMN_NAMES",
            skip: 2,
            sort: "COLUMN_NAME",
            deep: [
                {
                    s_key: "SOURCE_COLLECTION_COLUMN_NAME",
                    t_instance: "TARGET_INSTANCE_NAME",
                    t_db: "TARGET_DATABASE_NAME",
                    t_col: "TARGET_COLLECTION_NAME",
                    t_key: "TARGET_COLLECTION_COLUMN_NAME",
                    find: {
                        "COLUMN_NAME": "COLUMN_VALUE"
                    },
                    isMultiple: true,
                    limit: 10,
                    select: "COMMA_SEPARATED_COLUMN_NAMES",
                    skip: 2,
                    sort: "COLUMN_NAME",
                }
            ]
        }
    ]
},
--8<-- [end:queryParamsWithFullDeep]


--8<-- [start:headersExplain]

<table>
    <tr>
        <th>Header</th>
        <th>Description</th>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">x-am-response-case</a></td>
        <td>
            It will change the response keys text as requested case.
            ```json
            "x-am-response-case": "camelCase"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">noChange</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">camelCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">capitalCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">constantCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">dotCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">headerCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">noCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">paramCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">pascalCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">pathCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">sentenceCase</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-case">snakeCase</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-object-type">x-am-response-object-type</a></td>
        <td>
            To get flat response we use this request header.
            ```json
            "x-am-response-object-type": "make_flat"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-object-type">no_action</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-response-object-type">make_flat</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-meta">x-am-meta</a></td>
        <td>
            To get the meta-data of the call : answered in the admin panel only (API Testing).
            ```json
            "x-am-meta": "true"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-meta">false</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-meta">true</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-internationalization">x-am-internationalization</a></td>
        <td>
            We can get backend error messages in any user language and directly show them to the user in UI, so the user can take appropriate actions.
            <br>
            Provide saved internationalization name in request header.
            ```json
            "x-am-internationalization": "HINDI"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-run-in-sandbox">x-am-run-in-sandbox</a></td>
        <td>
            System will try to run requests in maximum provided sandbox, so if 1 provided every request will run in one sandbox, even if we have multiple sandbox with multiple API Maker instances.
            ```json
            "x-am-run-in-sandbox": "0"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-content-type-response">x-am-content-type-response</a></td>
        <td>
            We can provide response type in request header. As provided header value we can expect the response type.
            ```json
            "x-am-content-type-response": "application/json"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-content-type-response">application/json</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-content-type-response">text/xml</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-content-type-response">text/yaml</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control">x-am-cache-control</a></td>
        <td>
            To reset the cache of the requested API manually and get fresh data, we can use 'x-am-cache-control' request header.
            ```json
            "x-am-cache-control": "reset_cache"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control">no_action</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-cache-control">reset_cache</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data">x-am-get-encrypted-data</a></td>
        <td>
            Encrypt response data and get in to the response.
            ```json
            "x-am-get-encrypted-data": "get_data_and_encryption"
            ```
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data">no_encryption</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data">get_only_encryption</a> |
            <a href="/v4/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data">get_data_and_encryption</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-authorization">x-am-authorization</a></td>
        <td>
            Provide token of API user in "x-am-authorization" header which will be generated from API Users inside API Maker.
            ```json
            "x-am-authorization": "eyJhbGciOiJIUzI1NiIsdlRrblJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-user-authorization">x-am-user-authorization</a></td>
        <td>
            User token should be provided in 'x-am-user-authorization' header which will be generated based on some database user if required.
            ```json
            "x-am-user-authorization": "eyJhbGciOiJIpc1BydlRrblJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-aws-authorization">x-aws-authorization</a></td>
        <td>
            Provide AWS Cognito token in request header 'x-aws-authorization', if required.
            ```json
            "x-aws-authorization": "eyJhbGciOiJIUc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-google-authorization">x-google-authorization</a></td>
        <td>
            Provide Google user token in request header 'x-google-authorization', if required.
            ```json
            "x-google-authorization": "eyJhbGceyJpc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-azure-authorization">x-azure-authorization</a></td>
        <td>
            Provide Azure active directory token in request header 'x-azure-authorization', if required.
            ```json
            "x-azure-authorization": "eyJhbGciOiJIUzI1NiIJpc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-no-compression">x-no-compression</a></td>
        <td>
            If user do not send 'x-no-compression' in request header, and response characters are more than value of "maxCharsResToCache" than the response will be compressed.
            ```json
            "x-no-compression": "true"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-sandbox-timeout">x-am-sandbox-timeout</a></td>
        <td>
            If any API did not give a response within given time, the sandbox will break and give a proper error message in the response.
            ```json
            "x-am-sandbox-timeout": "13000"  // milliseconds
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-encrypted-payload">x-am-encrypted-payload</a></td>
        <td>
            When user sent encrypted payload, user must have to sent "x-am-encrypted-payload:true".
            ```json
            "x-am-encrypted-payload": "true"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v4/docs/apis-all/header/requestHeader.html#x-am-tenant-username">x-am-tenant-username</a></td>
        <td>
            The tenant of the request, for a <a href="/v4/docs/features/multi-tenant.html">multi-tenant</a> instance, which looks it up in its own tenants table. Or name the tenant in the path instead: "crm::acme".
            ```json
            "x-am-tenant-username": "acme"
            ```
        </td>
    </tr>
</table>

--8<-- [end:headersExplain]

--8<-- [start:summaryQueryParamTable]

| Key                                             | Value                                                           |
|-------------------------------------------------| --------------------------------------------------------------- |
| **[find](/v4/docs/apis-all/query-params/find.html)** | ?find={first_name:'Bob'}                                        |
| **[skip](/v4/docs/apis-all/query-params/query-params.html#skip)** | 2                                                               |
| **[limit](/v4/docs/apis-all/query-params/query-params.html#limit)**           | 2                                                               |
| **[sort](/v4/docs/apis-all/query-params/query-params.html#sort)**           | customer_id                                                     |
| **[select](/v4/docs/apis-all/query-params/select.html)**         | ?select=first_name,customer_id                                  |
| **[deep](/v4/docs/apis-all/query-params/deep.html)**             | ?deep=[{s_key:'customer_id,t_col: 'products',t_key:'owner_id'}] |
| **[getTotalCount](/v4/docs/apis-all/query-params/query-params.html#getTotalCount)** | true                                                            |
| All table fields                                | You can use any column name as query params.                    |

--8<-- [end:summaryQueryParamTable]


--8<-- [start:EAPIId]
Schema APIs

- SCHEMA_GET_ALL
- SCHEMA_GET_ALL_STREAM
- SCHEMA_GET_BY_ID
- SCHEMA_POST_BULK_INSERT
- SCHEMA_MASTER_SAVE
- SCHEMA_ARRAY_OPERATIONS
- SCHEMA_UPDATE_MANY
- SCHEMA_PUT_UPDATE_BY_ID
- SCHEMA_PUT_REPLACE_BY_ID
- SCHEMA_DEL_DELETE_BY_ID
- SCHEMA_POST_QUERY
- SCHEMA_POST_QUERY_STREAM
- SCHEMA_POST_QUERY_DELETE
- SCHEMA_POST_AGGREGATE
- SCHEMA_POST_COUNT
- SCHEMA_GET_DISTINCT
- SCHEMA_POST_DISTINCT_QUERY

Generated APIs

- GEN_GET_ALL
- GEN_GET_ALL_STREAM
- GEN_GET_BY_ID
- GEN_POST_BULK_INSERT
- GEN_MASTER_SAVE
- GEN_ARRAY_OPERATIONS
- GEN_UPDATE_MANY
- GEN_PUT_UPDATE_BY_ID
- GEN_PUT_REPLACE_BY_ID
- GEN_DEL_DELETE_BY_ID
- GEN_POST_QUERY
- GEN_POST_QUERY_STREAM
- GEN_POST_QUERY_DELETE
- GEN_POST_AGGREGATE
- GEN_POST_COUNT
- GEN_GET_DISTINCT
- GEN_POST_DISTINCT_QUERY

System APIs

- EXECUTE_PLAIN_QUERY
- ENCRYPT_DATA
- DECRYPT_DATA
- HASH_DATA
- GET_TOKEN
- CALL_EXTERNAL_API
- GET_SECRET
- GET_REDIS_KEY
- SET_REDIS_KEY
- REMOVE_REDIS_KEY
- RESET_REDIS_CACHE_DB
- RESET_REDIS_CACHE_CUSTOM_APIS
- RESET_REDIS_CACHE_SYSTEM_APIS
- GET_TABLE_META
- CREATE_INDEXES
- DROP_INDEXES
- GET_INDEXES
- EMIT_EVENT
- EMIT_EVENT_WS
- IS_VALID_DATA_FOR_TABLE
- IS_VALID_DATA_FOR_CUSTOM_API
- MULTI_TENANT_INSTANCE_UPDATED
- IS_VALID_CONNECTION_STRING

--8<-- [end:EAPIId]

--8<-- [start:queryParamsAll]
queryParams: {
    find: {
        first_name: 'James',
    },
},
--8<-- [end:queryParamsAll]


--8<-- [start:responseSuccess]
```json title="A successful answer"
{
    "success": true,
    "statusCode": 200,
    "data": [ { "customer_id": 1, "first_name": "Bob", "last_name": "Lin" } ],
    "totalCount": 5
}
```

- `data` holds the result. `totalCount` comes only with `getTotalCount=true`.
- A key with nothing to say is not sent : `warnings` comes only when there are some.
--8<-- [end:responseSuccess]

--8<-- [start:responseError]
```json title="A refused request"
{
    "success": false,
    "statusCode": 400,
    "errors": [
        { "type": "required", "field": "first_name", "message": "Please provide valid 'first_name' field with type 'string'.", "code": 400 }
    ]
}
```

- `errors` lists every problem found. Each has a `code` and a `message`. A value the schema refuses also names its `field` and the `type` of the rule.
--8<-- [end:responseError]

--8<-- [start:genVsSchema]
!!! info "Generated (`/api/gen`) or schema (`/api/schema`) ?"
    Both families offer the same operations on the same URL pattern. The **schema APIs** read the [schema](/v4/docs/schema/schema.html) of the table : values are converted to their types, validated, encrypted, defaulted and numbered before they reach the database. The **generated APIs** are schemaless : they pass your data as it is, so a number sent as `"22"` stays a string. Use the schema APIs for the tables your application writes to, and the generated APIs for quick reads and for tables without a schema.
--8<-- [end:genVsSchema]

--8<-- [start:authShort]
!!! note "Who can call it"
    Every database API needs the token of an [API user](/v4/docs/apis-security/api-user-permission.html) in `x-am-authorization`, and a group of that API user must grant this API of this table. When the settings of the table name an auth provider, the token of the person (`x-am-user-authorization`, or the header of the provider) is needed as well. Public APIs (`apiAccessType: IS_PUBLIC`) skip both. See [How API Maker works](/v4/docs/getting-started/how-it-works.html#the-two-gates).
--8<-- [end:authShort]

--8<-- [start:fromCodeDb]
!!! tip "The same API from your code"
    Custom APIs, hooks, schedulers, events and test cases call the database APIs through `g.sys.db` (schema APIs) and `g.sys.db.gen` (generated APIs), with the same headers and query params. The [code examples](/v4/examples/sys/db/getAll.html) show every call.
--8<-- [end:fromCodeDb]

--8<-- [start:pathLegend]
| Segment | Meaning |
|---|---|
| `/api/schema` or `/api/gen` | The family : schema APIs apply the schema of the table, generated APIs are schemaless. |
| `user-path` | The **API path** of the admin or developer account which owns the instance (`admin` for the first admin). It is shown on the profile of the account. |
| `instance` | The name of the instance (the database server) in API Maker. For a tenant of a [multi-tenant](/v4/docs/features/multi-tenant.html) instance : `instance::tenant`. |
| `database` | The database on that server. |
| `table` | The table or collection. |
--8<-- [end:pathLegend]

The files of the API Maker Launchpad release offered on https://apimaker.dev/download, in
https://images.apimaker.dev/prod/api_maker_launchpad/ (the version is in the name of each file). A new release changes the
version in every link : scripts/build.sh of the Launchpad repository writes it here and in the download page of the website
(src/app/download/local-run-release.ts).

--8<-- [start:localRunDownloads]
<div class="am-dl">
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">⌘</span>macOS</span>
<span class="am-dl__req">13 Ventura or later · Apple silicon and Intel</span>
<span class="am-dl__row"><span class="am-dl__arch">Universal</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-macos-universal.dmg">Disk image <b>.dmg</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-macos-universal.zip">Zip <b>.zip</b></a></span>
<span class="am-dl__note">Open the .dmg and drag the app to Applications.</span>
</div>
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">⊞</span>Windows</span>
<span class="am-dl__req">Windows 10 and 11</span>
<span class="am-dl__row"><span class="am-dl__arch">x64</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-windows-amd64-setup.exe">Installer <b>.exe</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-windows-amd64.zip">Portable <b>.zip</b></a></span>
<span class="am-dl__row"><span class="am-dl__arch">ARM64</span><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-windows-arm64-setup.exe">Installer <b>.exe</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-windows-arm64.zip">Portable <b>.zip</b></a></span>
<span class="am-dl__note">Installs for your user, no administrator rights needed.</span>
</div>
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">&gt;_</span>Linux</span>
<span class="am-dl__req">Ubuntu 22.04+, Debian 12+, Fedora 39+</span>
<span class="am-dl__row"><span class="am-dl__arch">x64</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_launchpad/api-maker-launchpad_1.4.0_amd64.deb">Debian, Ubuntu <b>.deb</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-linux-amd64.tar.gz">Any distro <b>.tar.gz</b></a></span>
<span class="am-dl__row"><span class="am-dl__arch">ARM64</span><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/api-maker-launchpad_1.4.0_arm64.deb">Debian, Ubuntu <b>.deb</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_launchpad/API-Maker-Launchpad-1.4.0-linux-arm64.tar.gz">Any distro <b>.tar.gz</b></a></span>
<span class="am-dl__note">Needs GTK 3 and WebKitGTK 4.1 ; the .deb installs them.</span>
</div>
<div class="am-dl__foot">Version 1.4.0 · the SHA-256 checksum of every file and the install steps are on <a href="https://apimaker.dev/download">apimaker.dev/download</a></div>
</div>
--8<-- [end:localRunDownloads]

--8<-- [start:addConnectionString]
## Add it to API Maker

An instance never holds the connection string itself : it names a key of your [default secret](/v4/docs/secrets/secrets.html), where the string stays encrypted, out of Git.

<ol class="am-steps">
<li><strong>Put the string in the secret</strong> <b>Security → Secret Management</b> → <code>Default</code>. Add it under <code>common.connectionString</code>, with a name of your choice, and save.</li>
<li><strong>Create the instance</strong> <b>Development → Instance API (DB API)</b> → add an instance : pick the database type, give it a name, and pick the key of the secret under <b>Connection</b>.</li>
<li><strong>Test it</strong> <b>Test Instance</b> connects with the string. An instance which can not reach its database is not saved, and the form says why.</li>
</ol>

**Connection String Sandbox** is optional : a second key, for code which runs in a sandbox and reaches the database by another address than API Maker does.
--8<-- [end:addConnectionString]

--8<-- [start:mysqlFamily]
API Maker reads the user, the password, the host, the port and the database, and nothing else : options after `?` are not read (`?multipleStatements=true` in the sample secret changes nothing).

!!! warning "No TLS to MySQL and MariaDB"
    API Maker v4 connects to MySQL, MariaDB, Percona Server and TiDB without TLS. Keep the database on the same server or on a private network, or reach it through an SSH tunnel or a VPN. A server which requires TLS (`require_secure_transport=ON`, the default of some managed services) refuses the connection.
--8<-- [end:mysqlFamily]

--8<-- [start:mysqlErrors]
<div class="am-says" markdown>

| What you see | What to check |
|---|---|
| `Access denied for user 'app'@'10.0.0.2'` | The password, and a user allowed from the address of API Maker : `CREATE USER 'app'@'10.0.0.2'`, or `'app'@'%'`. |
| `SELECT command denied to user 'app'@'10.0.0.2' for table 'orders'` | The user has no rights in the database the request names : `GRANT SELECT, INSERT, UPDATE, DELETE ON crm.* TO 'app'@'%';` |
| A timeout, or the connection refused | The server listens on the network (`bind-address`), the firewall lets API Maker in, the port is right. |
| `Invalid URL : …` | The string starts with `mysql://` or `mariadb://` and names a host. |
| The server asks for TLS | Not supported, see above. |

</div>
--8<-- [end:mysqlErrors]

The end of the page of each operation of a table (docs/v4/docs/apis-all/schema-apis/*.md) : what every operation shares
is written once, on the pages it links to.

--8<-- [start:opFooter]
## Headers and errors

This operation takes the [request headers](/v4/docs/apis-all/header/requestHeader.html) of every API. It answers the [envelope](/v4/docs/apis-all/response-format.html), with the [status codes](/v4/docs/apis-all/response-format.html#status-codes) and the [messages](/v4/docs/apis-all/error-codes.html) of every API.

Related : [All APIs](/v4/docs/apis-all/overview.html) · [Table schema](/v4/docs/schema/schema.html) · [Pre hooks](/v4/docs/apis-all/hooks/preHook-api.html) · [Post hooks](/v4/docs/apis-all/hooks/postHook-api.html) · [API group permission](/v4/docs/apis-security/api-group-permission.html)
--8<-- [end:opFooter]

The end of the page of each system API (docs/v4/docs/apis-all/system-apis/*.md).

--8<-- [start:sysFooter]
## Access, headers and errors

- Over HTTP, a system API answers only once its [settings](/v4/docs/settings/systemApiSettings.html) open it : `TOKEN_ACCESS` (the token of an API user whose [group](/v4/docs/apis-security/api-group-permission.html) grants this system API) or `IS_PUBLIC`. Without settings it is `NO_ACCESS` : only your code (`g.sys`) and the admin panel reach it.
- The settings can also keep the answer in the cache, or ask for the token of a person (`authProviders`). [Pre and post hooks](/v4/docs/apis-all/hooks/preHook-api.html) run around it, as around any API.
- It takes the [request headers](/v4/docs/apis-all/header/requestHeader.html) and answers the [envelope](/v4/docs/apis-all/response-format.html). `401` : no valid token, or the API is `NO_ACCESS`. `403` : no group grants it. `400` : the body is wrong, and the message names the key.

Related : [All APIs](/v4/docs/apis-all/overview.html#system-apis) · [System API settings](/v4/docs/settings/systemApiSettings.html) · [System APIs from code](/v4/examples/sys/system/system.html)
--8<-- [end:sysFooter]
