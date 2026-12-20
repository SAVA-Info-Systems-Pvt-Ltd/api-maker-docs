--8<-- [start:headerAll]
headers: {
    "x-am-response-case": "capitalCase", // noChange | camelCase | capitalCase | constantCase | dotCase | headerCase | noCase | paramCase | pascalCase | pathCase | sentenceCase | snakeCase
    "x-am-response-object-type": "make_flat", // no_action | make_flat
    "x-am-meta": "true", // true, false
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
- `instance: "crm::acme"` works on the database of the tenant `acme` of the [multi-tenant](/v1/docs/features/multi-tenant.html) instance `crm`.
- With `instance: "crm"`, the call works on the database of the tenant of the request: a custom API called with the [x-am-tenant-username](/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username) header passes it on to the APIs it calls. A request without a tenant works on the structure database.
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
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-response-case">x-am-response-case</a></td>
        <td>
            It will change the response keys text as requested case.
            ```json
            "x-am-response-case": "camelCase"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#nochange-response">noChange</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#camelcase-response">camelCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#capitalcase-response">capitalCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#constantcase-response">constantCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#dotcase-response">dotCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#headercase-response">headerCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#nocase-response">noCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#paramcase-response">paramCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#pascalcase-response">pascalCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#pathcase-response">pathCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#sentencecase-response">sentenceCase</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#snakecase-response">snakeCase</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-response-object-type">x-am-response-object-type</a></td>
        <td>
            To get flat response we use this request header.
            ```json
            "x-am-response-object-type": "make_flat"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#no-action">no_action</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#make-flat">make_flat</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-meta">x-am-meta</a></td>
        <td>
            To get the meta-data of requested API.
            ```json
            "x-am-meta": "true"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#false">false</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#true">true</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-internationalization">x-am-internationalization</a></td>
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
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-run-in-sandbox">x-am-run-in-sandbox</a></td>
        <td>
            System will try to run requests in maximum provided sandbox, so if 1 provided every request will run in one sandbox, even if we have multiple sandbox with multiple API Maker instances.
            ```json
            "x-am-run-in-sandbox": "0"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-content-type-response">x-am-content-type-response</a></td>
        <td>
            We can provide response type in request header. As provided header value we can expect the response type.
            ```json
            "x-am-content-type-response": "application/json"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#applicationjson">application/json</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#textxml">text/xml</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#textyaml">text/yaml</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-cache-control">x-am-cache-control</a></td>
        <td>
            To reset the cache of the requested API manually and get fresh data, we can use 'x-am-cache-control' request header.
            ```json
            "x-am-cache-control": "reset_cache"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#no-action-to-cache">no_action</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#reset-cache">reset_cache</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-get-encrypted-data">x-am-get-encrypted-data</a></td>
        <td>
            Encrypt response data and get in to the response.
            ```json
            "x-am-get-encrypted-data": "get_data_and_encryption"
            ```
            <a href="/v1/docs/apis-all/header/requestHeader.html#no-encryption">no_encryption</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#get-only-encryption">get_only_encryption</a> |
            <a href="/v1/docs/apis-all/header/requestHeader.html#get-data-and-encryption">get_data_and_encryption</a>
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-authorization">x-am-authorization</a></td>
        <td>
            Provide token of API user in "x-am-authorization" header which will be generated from API Users inside API Maker.
            ```json
            "x-am-authorization": "eyJhbGciOiJIUzI1NiIsdlRrblJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-user-authorization">x-am-user-authorization</a></td>
        <td>
            User token should be provided in 'x-am-user-authorization' header which will be generated based on some database user if required.
            ```json
            "x-am-user-authorization": "eyJhbGciOiJIpc1BydlRrblJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-aws-authorization">x-aws-authorization</a></td>
        <td>
            Provide AWS Cognito token in request header 'x-aws-authorization', if required.
            ```json
            "x-aws-authorization": "eyJhbGciOiJIUc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-google-authorization">x-google-authorization</a></td>
        <td>
            Provide Google user token in request header 'x-google-authorization', if required.
            ```json
            "x-google-authorization": "eyJhbGceyJpc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-azure-authorization">x-azure-authorization</a></td>
        <td>
            Provide Azure active directory token in request header 'x-azure-authorization', if required.
            ```json
            "x-azure-authorization": "eyJhbGciOiJIUzI1NiIJpc1BdlRrlJlcS"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-no-compression">x-no-compression</a></td>
        <td>
            If user do not send 'x-no-compression' in request header, and response characters are more than value of "maxCharsResToCache" than the response will be compressed.
            ```json
            "x-no-compression": "true"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-sandbox-timeout">x-am-sandbox-timeout</a></td>
        <td>
            If any API did not give a response within given time, the sandbox will break and give a proper error message in the response.
            ```json
            "x-am-sandbox-timeout": "13000"  // milliseconds
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-encrypted-payload">x-am-encrypted-payload</a></td>
        <td>
            When user sent encrypted payload, user must have to sent "x-am-encrypted-payload:true".
            ```json
            "x-am-encrypted-payload": "true"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="/v1/docs/apis-all/header/requestHeader.html#x-am-tenant-username">x-am-tenant-username</a></td>
        <td>
            The tenant of the request, for a <a href="/v1/docs/features/multi-tenant.html">multi-tenant</a> instance, which looks it up in its own tenants table. Or name the tenant in the path instead: "crm::acme".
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
| **[find](/v1/docs/apis-all/query-params/find.html)** | ?find={first_name:'Bob'}                                        |
| **[skip](/v1/docs/apis-all/query-params/skip.html)** | 2                                                               |
| **[limit](/v1/docs/apis-all/query-params/limit.html)**           | 2                                                               |
| **[sort](/v1/docs/apis-all/query-params/sort.html)**           | customer_id                                                     |
| **[select](/v1/docs/apis-all/query-params/select.html)**         | ?select=first_name,customer_id                                  |
| **[deep](/v1/docs/apis-all/query-params/deep.html)**             | ?deep=[{s_key:'customer_id,t_col: 'products',t_key:'owner_id'}] |
| **[getTotalCount](/v1/docs/apis-all/query-params/getTotalCount.html)** | true                                                            |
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
- CUSTOM_USER_CACHING
- RESET_REDIS_CACHE_DB
- RESET_REDIS_CACHE_CUSTOM_APIS
- RESET_REDIS_CACHE_SYSTEM_APIS
- RESET_REDIS_CACHE_TP_APIS
- GET_TABLE_META
- EMIT_EVENT
- EMIT_EVENT_WS
- IS_VALID_DATA_FOR_TABLE
- IS_VALID_DATA_FOR_CUSTOM_API
- IS_VALID_DATA_FOR_THIRD_PARTY_API

--8<-- [end:EAPIId]



--8<-- [start:packageJSONExplain]

<table>
    <tr>
        <td><a href="">serverName</a></td>
        <td>
            It will be seen in nodes summary dashboard, so you can easily identify different servers.
            ```json
            "Default" : "server1"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">processTitle</a></td>
        <td>
            This will be title of API Maker process when it starts.
            ```json
            "Default" : "api_maker_be"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">cpuCount</a></td>
        <td>
            1 = default. One API Maker process will be created.<br/>
            AUTO = If you give this value, it will create N number of processes where N = CPU core.<br/>
            2 = It will create 2 API Maker processes.
            ```json
            "Default" : "1"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">port</a></td>
        <td>
            API Maker will start on this port.
            ```json
            "Default" : "38246"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">wsPort</a></td>
        <td>
           API Maker will start WebSocket connection on this port. So frontend or mobile app can connect to this port for WebSocket notifications.
           ```json
            "Default" : "38245"
           ```
        </td>
    </tr>
    <tr>
        <td><a href="">mongo_db_connection</a></td>
        <td>
            Database connection string of API Maker`s internal use.
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">logs</th>
    </tr>
    <tr>
        <td><a href="">enableLogs</a></td>
        <td>
            If true, logging is enable.
            ```json
            "Default" : "true"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">mongo_db_connection_logs</a></td>
        <td>
            Logging database connection string. API Maker will store user's logs in this database.
        </td>
    </tr>
    <tr>
        <td><a href="">logRemoveSchedulerInterval</a></td>
        <td>
            API Maker will start log removal scheduler based on this value.<br/>
            Default is every day.
            ```json
            "Default" : "0 0 0 * * *"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">maxLogsCount</a></td>
        <td>
            Maximum amount of logs to keep in log database.<br/>
            API Maker will run scheduler based on `logRemoveSchedulerInterval` and remove older logs.
            ```json
            "Default" : "100000"
            ```
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">redisInternal</th>
    </tr>
    <tr>
        <td colspan="2">
            Used by API Maker for it's internal use.<br/>
            It stores user's auto increment values in this redis.<br/>
            Clustering supported.
        </td>
    </tr>
    <tr>
        <td><a href="">nodes</a></td>
        <td>List of redis nodes.</td>
    </tr>
    <tr>
        <td><a href="">port</a></td>
        <td>
            Internal redis port.
            ```json
            "Default" : "6379"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">host</a></td>
        <td>
            Internal redis host.
            ```json
            "Default" : "127.0.0.1"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">pass</a></td>
        <td>
            Internal redis password.
        </td>
    </tr>
    <tr>
        <td><a href="">maxCharsToStoreInConsoleLogs</a></td>
        <td>
            Console logs in custom code will allow these many characters to be stored for each admin & developer user, it will be cleared after that.<br/>
            AM version required >= 1.15.0
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">redisExternal</th>
    </tr>
    <tr>
        <td colspan="2">
            Used to give caching support for user's APIs.<br/>
            Clustering supported.
        </td>
    </tr>
    <tr>
        <td><a href="">nodes</a></td>
        <td>
            List of redis nodes.
        </td>
    </tr>
    <tr>
        <td><a href="">port</a></td>
        <td>
            External redis port.
            ```json
            "Default" : "6390"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">host</a></td>
        <td>
            External redis host.
            ```json
            "Default" : "127.0.0.1"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">pass</a></td>
        <td>External redis password.</td>
    </tr>
    <tr>
        <td><a href="">otherRedisClusterOptions</a></td>
        <td>
            Other redis cluster related options supported by ioredis NPM Package.
        </td>
    </tr>
    <tr>
        <td><a href="">redisValueExpireInSeconds</a></td>
        <td>
            Every key set by user in redis will expire automatically after this many seconds.<br/>
            It will keep redis clean.<br/>
            Ex : If you set value 29 over here, it means every key in redis expires after 29 seconds or TTL given by user while setting the key.
            ```json
            "Default" : "7200"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">maxCharsResToCache</a></td>
        <td>
            1000000 = If value has more than 1000000 characters, it will not be stored in redis.<br/>
            We should not store huge strings in redis.
            ```json
            "Default" : "1000000"
            ```
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">jwtOptions [For API Maker users sessions only]</th>
    </tr>
    <tr>
        <td><a href="">expiresIn</a></td>
        <td>
            We can specify Token expire time limit from here, it should be always number in seconds.
            ```json
            "Default" : "259200"    // 72 hours
            ```
            For your application's JWT token settings, Please log in into root user settings. 
        </td>
    </tr>
    <tr>
        <td><a href="">issuer</a></td>
        <td>
            Specify the API Maker issuer of JWT generator.
            ```json
            "Default" : "API Maker JWT Generator"
            ```
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">sandbox</th>
    </tr>
    <tr>
        <td><a href="">imageName: { sandboxNode : }</a></td>
        <td>
            ```json
            "Default": "am/sandbox-node, nodejs sandbox image name"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">sandboxReqTimeout</a></td>
        <td>
            Defines the maximum milliSecond allowed to complete the execution process.
            ```json
            "Default" : "13000"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">sandboxCountForAdmin</a></td>
        <td>
            Process will create these many sandbox environment containers to handle multiple requests.
            ```json
            "Default" : "2"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">sandboxMaxOldSpaceMB</a></td>
        <td>
            Default is 2500 or (total_memory / cpu_count) MB whichever is max.<br/>
            AM version required >= 1.10.0
        </td>
    </tr>
    <tr>
        <td><a href="">removeSandboxInactiveSinceMinutes</a></td>
        <td>
            Remove sandbox of admins which is not used since this minutes to free resources. 
            For that scheduler will run every (removeSandboxInactiveCron = 10) minutes to check these minutes.
            ```json
            "Default" : "5"
            ```
            <a href="">(Note : We can give like 0.25 float value also)</a>
        </td>
    </tr>
</table>

<table>
    <tr>
        <th colspan="2">defaultCreation</th>
    </tr>
    <tr>
        <td><a href="">apiUserPass</a></td>
        <td>
            Here, we can set password for the default API User.
            ```json
            "Default" : "12345"
            ```
        </td>
    </tr>
</table>


<table>
    <tr>
        <td><a href="">passCommunication</a></td>
        <td>
            Used for communication between API Maker frontend and API Maker backend.<br/>
            It is not used for user data transmission.<br/>
            It's value should be same in all servers of environment(dev|qa|uat|prod) of project.
        </td>
    </tr>
    <tr>
        <td><a href="">passJWT</a></td>
        <td>
            Used for generating jwt token.<br/>
            It's value should be same for all environments of that project in all server deployment.
        </td>
    </tr>
    <tr>
        <td><a href="">passDBEncryptDecrypt</a></td>
        <td>
            Values in API Maker mongoDB database and passwords in git repository, will be encrypted using this password.<br/>
            It's value should be same for all environments of that project in all server deployment.<br/>
            If value is not same, API Maker will not able to decrypt git repository values.
        </td>
    </tr>
    <tr>
        <td><a href="">feTransferDataValidityInSecondsDefault</a></td>
        <td>
            Encrypted data sent by frontend or mobile apps, will be expired after this many seconds.
            ```json
            "Default" : "15"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">refreshTokenValidForS</a></td>
        <td>
            Refresh token will be valid after these many seconds of expiring access token.
            ```json
            "Default" : "900"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">importDefaultUsers</a></td>
        <td>
            API Maker will insert default users from this JSON file when these emails are not present in API Maker's MongoDB.
            ```json
            "Default" : "src/json/DefaultUsers.json"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">compressThreshold</a></td>
        <td>
            If response is greater than 51200 characters then it will be compressed otherwise not.
            ```json
            "Defaults" : "51200" 
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">bodyLimit</a></td>
        <td>
            Defines the maximum payload in bytes, the server is allowed to accept.
            ```json
            "Default" : "10484711424" (9999MiB) 
            Google: Byte -> Mebibyte(MiB)
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">cron_job_time_zone</a></td>
        <td>
            API Maker's internal schedulers will run on this time zone.
            ```json
            "Default" : "Asia/Kolkata"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">store_url</a></td>
        <td>
            API Maker will install APIs from store from below URL. 
            ```json
            "Default" : "https://store.be.apimaker.dev"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">maximum_test_user_count</a></td>
        <td>
            Fetch maximum these many test usernames from table if count is not provided in schema
            ```json
            "Default" : "1000"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">uploadedFileCleaningSchedulerCron</a></td>
        <td>
            Scheduler will run every this much time and clean files which are older than uploadedFileRemoveOlderThanThisTimeInSeconds.<br/>
            Default : 30 minutes
            ```json
            "Default" : "0 */30 * * * *"
            ```
        </td>
    </tr>
    <tr>
        <td><a href="">uploadedFileRemoveOlderThanThisTimeInSeconds</a></td>
        <td>
            Remove uploaded files older than time specified in second at this field.<br/>
            Default : 1800 seconds (30 Minutes)
            ```json
            "Default" : "1800"
            ```
        </td>
    </tr>
</table>

--8<-- [end:packageJSONExplain]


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
    "totalCount": 5,
    "warnings": [],
    "logs": [],
    "meta": {}
}
```

- `data` holds the result, `totalCount` comes with `getTotalCount=true`, `warnings` and `logs` when there are some, `meta` with the header `x-am-meta: true`. Absent keys are simply not sent.
--8<-- [end:responseSuccess]

--8<-- [start:responseError]
```json title="A refused request"
{
    "success": false,
    "statusCode": 400,
    "errors": [
        { "type": "required", "field": "first_name", "message": "Please provide valid 'first_name' field with type 'string'.", "code": 400 }
    ],
    "warnings": []
}
```

- `errors` lists every problem found, each with its `code`, `message`, and for data problems the `field` and the `type` of the rule. The HTTP status of the reply is `statusCode`.
--8<-- [end:responseError]

--8<-- [start:genVsSchema]
!!! info "Generated (`/api/gen`) or schema (`/api/schema`) ?"
    Both families offer the same operations on the same URL pattern. The **schema APIs** read the [schema](/v1/docs/schema/schema.html) of the table : values are converted to their types, validated, encrypted, defaulted and numbered before they reach the database. The **generated APIs** are schemaless : they pass your data as it is, so a number sent as `"22"` stays a string. Use the schema APIs for the tables your application writes to, and the generated APIs for quick reads and for tables without a schema.
--8<-- [end:genVsSchema]

--8<-- [start:authShort]
!!! note "Who can call it"
    Every database API needs the token of an [API user](/v1/docs/apis-security/api-user-permission.html) in `x-am-authorization`, and a group of that API user must grant this API of this table. When the settings of the table name an auth provider, the token of the person (`x-am-user-authorization`, or the header of the provider) is needed as well. Public APIs (`apiAccessType: IS_PUBLIC`) skip both. See [How API Maker works](/v1/docs/getting-started/how-it-works.html#the-two-gates).
--8<-- [end:authShort]

--8<-- [start:fromCodeDb]
!!! tip "The same API from your code"
    Custom APIs, hooks, schedulers, events and test cases call the database APIs through `g.sys.db` (schema APIs) and `g.sys.db.gen` (generated APIs), with the same headers and query params. The [code examples](/v1/examples/sys/db/getAll.html) show every call.
--8<-- [end:fromCodeDb]

--8<-- [start:pathLegend]
| Segment | Meaning |
|---|---|
| `/api/schema` or `/api/gen` | The family : schema APIs apply the schema of the table, generated APIs are schemaless. |
| `user-path` | The **API path** of the admin or developer account which owns the instance (`admin` for the first admin). It is shown on the profile of the account. |
| `instance` | The name of the instance (the database server) in API Maker. For a tenant of a [multi-tenant](/v1/docs/features/multi-tenant.html) instance : `instance::tenant`. |
| `database` | The database on that server. |
| `table` | The table or collection. |
--8<-- [end:pathLegend]

The files of the API Maker Local Run release offered on https://apimaker.dev/download. A new release changes the
version in every link : keep them in step with api_maker_website/src/app/download/local-run-release.ts.

--8<-- [start:localRunDownloads]
<div class="am-dl">
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">⌘</span>macOS</span>
<span class="am-dl__req">13 Ventura or later · Apple silicon and Intel</span>
<span class="am-dl__row"><span class="am-dl__arch">Universal</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-macos-universal.dmg">Disk image <b>.dmg</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-macos-universal.zip">Zip <b>.zip</b></a></span>
<span class="am-dl__note">Open the .dmg and drag the app to Applications.</span>
</div>
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">⊞</span>Windows</span>
<span class="am-dl__req">Windows 10 and 11</span>
<span class="am-dl__row"><span class="am-dl__arch">x64</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-windows-amd64-setup.exe">Installer <b>.exe</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-windows-amd64.zip">Portable <b>.zip</b></a></span>
<span class="am-dl__row"><span class="am-dl__arch">ARM64</span><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-windows-arm64-setup.exe">Installer <b>.exe</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-windows-arm64.zip">Portable <b>.zip</b></a></span>
<span class="am-dl__note">Installs for your user, no administrator rights needed.</span>
</div>
<div class="am-dl__card">
<span class="am-dl__os"><span class="am-dl__icon">&gt;_</span>Linux</span>
<span class="am-dl__req">Ubuntu 22.04+, Debian 12+, Fedora 39+</span>
<span class="am-dl__row"><span class="am-dl__arch">x64</span><a class="am-dl__btn am-dl__btn--main" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/api-maker-local-run_1.0.0_amd64.deb">Debian, Ubuntu <b>.deb</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-linux-amd64.tar.gz">Any distro <b>.tar.gz</b></a></span>
<span class="am-dl__row"><span class="am-dl__arch">ARM64</span><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/api-maker-local-run_1.0.0_arm64.deb">Debian, Ubuntu <b>.deb</b></a><a class="am-dl__btn" href="https://images.apimaker.dev/prod/api_maker_local/1.0.0/API-Maker-Local-Run-1.0.0-linux-arm64.tar.gz">Any distro <b>.tar.gz</b></a></span>
<span class="am-dl__note">Needs GTK 3 and WebKitGTK 4.1 ; the .deb installs them.</span>
</div>
<div class="am-dl__foot">Version 1.0.0 · the SHA-256 checksum of every file and the install steps are on <a href="https://apimaker.dev/download">apimaker.dev/download</a></div>
</div>
--8<-- [end:localRunDownloads]
