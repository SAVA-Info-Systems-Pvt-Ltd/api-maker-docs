---
title: "API Rate Limiting: Limits per User and API"
description: "Rate limits in API Maker per end user, API user, tenant, header or IP, kept in your own database and counted in memory on each server."
keywords: rate limit, rate limiting, throttling, api quota, usage plan, 429 too many requests, retry-after, ratelimit headers, sliding window, fixed window, token bucket, gcra, burst, per user rate limit, per tenant, per ip, ip block, cloudflare, cf-connecting-ip, origin lock, redis rate limiter, distributed rate limit, API Maker
---

# Rate limiting

Rate limits decide how often each caller may call the APIs of your account : a free plan with 100 calls a day for each person, a pro plan with 10 000, five exports an hour, a partner's key limited apart, a scraper's network blocked until tonight. The plans and the rules are **rows of tables in your own database**, so your billing system, your back office or a line of SQL changes them, and every server applies the change at once.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

<!-- am-video: rate-limiting -->

<div class="am-facts" markdown>

| | |
|---|---|
| Where | `Dashboard → Security → Rate Limits` : Activity (the last hour, the usage), Limits (for everyone, and the plans), Callers (the rules), Try it, Settings. |
| The plans and rules | Tables of a database of yours : MongoDB, MySQL, MariaDB, PostgreSQL, SQL Server or Oracle. The page makes them in one click. |
| Who a count is for | The end user, the API user, the tenant, the IP address (an IPv6 address by its /64), a header, a query parameter, a field of the body or of the auth, or everyone together. |
| How calls are counted | Sliding window (the default), fixed window, or token bucket (GCRA) with a burst. A call can cost more than one. |
| Across servers | Each server counts in its memory : no call waits for Redis. The servers add their counts together in the Redis of the installation several times a second, so a limit holds for the whole installation. |
| Changes | Live : a row of your tables, a setting of the page or of an API applies on every server at once, with no restart. A count keeps going when its limit changes. |
| Answers | `RateLimit-Limit`, `RateLimit-Remaining`, `RateLimit-Reset`, `RateLimit-Policy` on every answer ; `429` with `Retry-After` for a call one too many ; `403` for a blocked caller. |
| From code | `g.sys.system.rateLimit`, `rateLimitStatus`, `resetRateLimit`, in all eight languages. |
| Never limited | The admin panel, and the calls your code makes (`g.sys.db`, `g.sys.customApi`). |
| Cost | Nothing measurable for an account without rate limits : the check stops at its first two questions. An account with them pays a lookup in memory per call : no round trip to Redis. |

</div>

--8<-- "docs/v4/common/diagrams/rate-limit-flow.html"

## Your first limit, step by step { #first }

Five calls a minute for each app, so that you see it work. Every number below came back from a server of ours.

**1. Add a limit for everyone.** Open **Security → Rate Limits**, tab **Limits**, **For everyone → Add a limit**. It needs no table and no plan :

--8<-- "docs/v4/common/screens/limit-new.html"

**2. Click On, and call.** The sixth call of the minute is refused. Every answer before it already said how many are left :

```text
1  200  RateLimit-Limit: 5   RateLimit-Remaining: 4
2  200  RateLimit-Limit: 5   RateLimit-Remaining: 3
3  200  RateLimit-Limit: 5   RateLimit-Remaining: 2
4  200  RateLimit-Limit: 5   RateLimit-Remaining: 1
5  200  RateLimit-Limit: 5   RateLimit-Remaining: 0
6  429  Retry-After: 39
        Too many calls : limit for everyone 'five a minute' allows 5 calls per minute
        for each API user. Try again in 39 seconds.
```

--8<-- "docs/v4/common/screens/limit-on.html"

**3. Teach your app to wait.** A `429` is no error to show at once. Wait the seconds the answer names, then ask again :

```js
async function politeFetch(url, options, tries = 3) {
  const res = await fetch(url, options)
  if (res.status !== 429 || tries <= 1) return res
  const seconds = Number(res.headers.get('retry-after') ?? 1)
  await new Promise(done => setTimeout(done, seconds * 1000))
  return politeFetch(url, options, tries - 1)
}
```

### How many calls to allow ? { #how-many }

A day has 86,400 seconds. So 10,000 calls a day are 0.12 calls a second on average. People do not spread their calls over the night, so plan for about ten times the average :

| Calls a day | On average | At the busiest moment | A limit which fits |
|---|---|---|---|
| 100 | One every 14 minutes | Less than 1 a minute | 100 a day, and 10 a minute |
| 1,000 | One every 86 seconds | 7 a minute | 1,000 a day, and 30 a minute |
| 10,000 | 0.12 a second | 1.2 a second | 10,000 a day, and 5 a second |
| 100,000 | 1.2 a second | 12 a second | 100,000 a day, and 40 a second |
| 1,000,000 | 11.6 a second | 116 a second | A plan of its own, and a look at the server |

Two limits work best together : a long one for the plan somebody pays for, and a short one against a loop which runs wild.

## Start

**One limit for everyone** needs no table : **Limits → For everyone → Add a limit**, name it, for example `per ip` with 60 calls a minute for each IP address. Then click **On** at the top of the page. Each limit for everyone is an item of the account, as a custom API is : a [Git](/v4/docs/Git/git.html) commit writes it into `src/rate_limits/<name>/<name>.yaml` and a pull saves it, so the same limits reach every environment. Its dialog shows its Git history.

**Plans for your customers** live in tables of your own database :

1. **Settings** : choose the instance and the database the plans live in, next to your users or your billing.
2. **Create tables…** shows the script which makes the three tables on that kind of database ; **Run it** runs it through the [table designer](/v4/docs/schema/table-designer.html), so the [migration recorder](/v4/docs/features/database-migration.html) can record it. MongoDB needs nothing : its collections are made by the first row.
3. **Limits → New plan** : `free`, 100 calls per day for each end user, every API. Name it the **default plan** in Settings : a caller with no plan of its own gets it.
4. Click **On** at the top of the page.

With plans in your database, the limits for everyone apply only while the tables can not be read (**Settings → Tables unreadable**).

Try a call on the **Try it** tab : it says the plan of a caller, every rule which counts it and what is left, without counting anything. On the **Callers** tab, the play button of a rule tries a call of its caller. Every explanation of the page is behind its **?** buttons.

## Change limits while the servers run

Every limit can change at any moment, for one caller or for all of them, and every server applies it at once : nothing is deployed, nothing restarts.

- **For one caller** : a row of `rate_limit_rules` puts a tenant, an API user, an end user, an address or a header on a plan, gives it a limit of its own, blocks it or lets it through, until a date or for ever. The plan column and the own limits column of your users do the same from your users table.
- **For a plan** : the rows of `rate_limit_plans`. Your billing system writes them when a customer buys a bigger plan.
- **How it reaches the servers** : a row written through API Maker (the page, an API of the table, `g.sys.db` from code) is told to every server, and the very next call follows it. A row written with SQL of your own shows within **Read the tables again** (30 seconds by default). The settings of the page and of an API apply on every server at once too.
- **The counts keep going** : a caller whose plan grows can go on at once ; one whose plan shrinks below what it used is refused at once. A limit which counts another way, or by another window, starts a new count.
- **Forget a count** : **Try it → Reset its counts** forgets the counts of one caller, on every server.

## The tables

The column names are the same on every kind of database, and none is a word a database keeps for itself (`limit`, `by`, `plan` and `until` are, somewhere) : your own SQL reads them without quotes. Oracle makes them in capitals, as Oracle names what is made without quotes.

### `rate_limit_plans` : the limits of each plan

One row is one limit of a plan. A plan with three rows has three limits : a call is counted by every one whose APIs it is for.

| Column | Example | What it says |
|---|---|---|
| `plan_name` | `pro` | The plan. |
| `apis` | `*`, `custom/export*`, `table/mysql/shop/orders/*` | Which APIs (patterns, comma separated). `*` is every API. |
| `count_by` | `authUser`, `tenant`, `ip`, `header:x-shop-id` | Who a count belongs to : parts joined by `+`. |
| `max_calls` | `10000` | The calls a window takes. |
| `window_seconds` | `86400` | How long a window lasts. Fractions are fine, a year at most. |
| `algorithm` | `slidingWindow` | `slidingWindow`, `fixedWindow` or `tokenBucket`. |
| `burst` | `20` | Token bucket : the calls taken at once. `0` is `max_calls`. |
| `call_cost` | `1` | What one call counts for. |
| `active` | `1` | `0` turns a row off without deleting it. |
| `note` | `exports` | Free text : the page and the 429 answer say it. |

```sql title="A free and a pro plan, in MySQL"
INSERT INTO rate_limit_plans (plan_name, apis, count_by, max_calls, window_seconds) VALUES
    ('free', '*', 'authUser', 100, 86400),
    ('free', 'custom/export*', 'authUser', 2, 3600),
    ('pro', '*', 'authUser', 10000, 86400);
```

### `rate_limit_rules` : who is on which plan, blocked, allowed or limited apart

| Column | Example | What it says |
|---|---|---|
| `match_type` | `user`, `apiUser`, `tenant`, `ip`, `header:x-api-key` | What the row matches. |
| `match_value` | `65f1…`, `acme`, `203.0.113.0/24` | The value. An `ip` row takes an address or a network. |
| `action` | `plan`, `limit`, `block`, `allow` | What happens. |
| `plan_name` | `enterprise` | `plan` : the plan the caller gets. |
| `apis`, `count_by`, `max_calls`, `window_seconds`, `algorithm`, `burst` | | `limit` : one more limit for this caller, besides its plan. |
| `ends_at` | `2026-12-01 00:00` | When the row ends : a trial, a ban for the night. Empty is never. |
| `active`, `note` | | As for the plans. |

```sql title="Acme is on pro until December ; a network is blocked for an hour (PostgreSQL)"
INSERT INTO rate_limit_rules (match_type, match_value, action, plan_name, ends_at) VALUES
    ('tenant', 'acme', 'plan', 'pro', '2026-12-01 00:00:00+00');
INSERT INTO rate_limit_rules (match_type, match_value, action, ends_at, note) VALUES
    ('ip', '198.51.100.0/24', 'block', now() + interval '1 hour', 'scraper');
```

### `rate_limit_usage` : what each caller used

Turned on in Settings, the totals of every caller go into this table once each period (a minute by default) is over (`period_start`, `period_seconds`, `plan_name`, `rule_name`, `who`, `calls`, `refused`, `cost_total`) : for billing, dashboards and alerts from your own database. They are counted in Redis with the call and written by one server at a time, in one call of the table's API : nothing is written per call.

### Columns of your users

When your users sign in through an [auth provider](/v4/docs/authorization/AMDB.html), their row is read with their token anyway. Name a few of its columns in Settings and they cost nothing :

| Setting | Column of the user | What it does |
|---|---|---|
| plan | `rate_plan` | The plan of the person. |
| until | `rate_plan_until` | The plan of the column applies until then : after, the next place decides. |
| blocked | `rate_blocked` | `1` refuses every call of the person (403). |
| own limits | `rate_limits` | JSON : `{ "custom/export*": { "maxCalls": 50, "windowSeconds": 3600 } }` over the limit of the plan with the same APIs, or a limit of its own. |

## Which plan, which limits

For each call, once its caller is known, the first place which says something decides :

1. A row of the rules which **blocks** the caller : `403`. A row which **allows** it : no limit at all.
2. The **blocked** column of the user : `403`.
3. The **plan** : a rule for this user ; the plan column of the user (while its end is not passed) ; a rule for the API user, then the tenant, then a header, then the address ; a group of the person, then of the API user, named like a plan ; the default plan.

The call is then counted by every limit of its plan whose APIs it is for (the user's own limits over them), every `limit` rule which matches the caller, and the [rules of the settings of its API](#the-settings-of-an-api).

### The names of the APIs

| API | Its name | Patterns |
|---|---|---|
| An API of a table | `table/<instance>/<database>/<table>/<API id>` | `table/mysql/shop/*`, `table/*/*/orders/GEN_GET_ALL` |
| A custom API | `custom/<name>` | `custom/export*` |
| A system API | `system/<id>` | `system/GET_TOKEN` |

`*` stands for any text, `/` included.

### Who a count belongs to

| Part | The count of… |
|---|---|
| `authUser` | each end user of an auth provider (the default). Without one : the API user, then the address. |
| `apiUser` | each API user (the application of the token). |
| `tenant` | each tenant. |
| `ip` | each address : an IPv6 address by its /64. Loose limits only : an office, a mobile carrier or a Cloudflare Worker shares one address among many. |
| `account` | everyone together. |
| `header:<name>`, `query:<name>`, `param:<name>` | each value of a header, of a parameter. |
| `body:<path>`, `auth:<path>` | each value of a field of the body (`customer.id`), of `g.req.auth` (`authAMDB.companyId`). |

Parts join with `+` : `tenant+header:x-shop-id` counts each shop of each tenant. A part the call does not have stands for the address, so nobody is counted with everybody else.

### The algorithms

| Algorithm | How it counts |
|---|---|
| **Sliding window** (default) | The calls of this window, plus the part of the last one still inside the last `window_seconds`. No burst at the edge of a window : the right choice for most limits. |
| **Fixed window** | One count per window of the clock (12:00 to 12:01). The simplest ; around the edge of a window twice the limit can pass. |
| **Token bucket** (GCRA) | A bucket of `burst` calls, filled again at `max_calls` per `window_seconds` : short bursts, then a steady rate. Good for AI calls and webhooks. |

## The settings of an API

The settings code of a database, a table, an API of a table, a [custom API](/v4/docs/apis-all/custom-apis/user-created-custom-api.html) or a [system API](/v4/docs/settings/systemApiSettings.html) can say more with `rateLimit`. The closest level wins, as for the other settings (API, then table, then database).

```typescript title="An export which counts for ten calls, and a health check nothing limits"
import * as T from 'types';

let settings: T.IInstanceApiSettingsTypes = {
    apiAccessType: T.EAPIAccessType.TOKEN_ACCESS,
    rateLimit: {
        // skip: true,            // no limit for this API at all : a health check, the webhook of a partner
        cost: 10,                 // one call of this API counts for ten calls of every plan limit
        rules: [                  // limits of this API alone, besides the plans
            { name: 'exports', countBy: 'authUser', maxCalls: 5, windowSeconds: 3600 },
        ],
    },
};
module.exports = settings;
```

## Limits from code

`g.sys.system.rateLimit` counts a call against a limit your code names : the key is any text of your account (`export:<customer>`), and every run of your code counts it in one place, on every server, in every sandbox and runner. The agent of the runner asks Redis itself : the call never goes through the server.

| To | Call |
|---|---|
| Count | `rateLimit({ key, maxCalls, windowSeconds, algorithm, burst, cost, throwIfLimited })` → `{ allowed, key, limit, remaining, resetInSeconds, retryAfterSeconds }` |
| Look | `rateLimitStatus({ key, maxCalls, windowSeconds, algorithm })` : the calls left now, counting nothing |
| Forget | `resetRateLimit(key)` : the next call starts a new window, for every algorithm |
| Refused | `allowed: false` and `retryAfterSeconds` ; with `throwIfLimited: true` a `429` error your API answers as it is |

=== "TypeScript"

    ```typescript title="Ten exports a day for each customer" linenums="1"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        const customer = g.req.body.customer;
        // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
        const quota = await g.sys.system.rateLimit({ key: `export:${customer}`, maxCalls: 10, windowSeconds: 86400, throwIfLimited: true });
        return { exported: true, exportsLeftToday: quota.remaining };
    }
    module.exports = main;
    ```

=== "Python"

    ```python title="Ten exports a day for each customer" linenums="1"
    from am import G


    async def main(g: G):
        customer = g.req.body.customer
        # The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
        quota = await g.sys.system.rate_limit(f'export:{customer}', 10, 86400, throw_if_limited=True)
        return {'exported': True, 'exportsLeftToday': quota.remaining}
    ```

=== "PHP"

    ```php title="Ten exports a day for each customer" linenums="1"
    <?php
    function main(AmG $g)
    {
        $customer = $g->req->body->customer;
        // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
        $quota = $g->sys->system->rateLimit("export:{$customer}", 10, 86400, throwIfLimited: true);
        return ['exported' => true, 'exportsLeftToday' => $quota->remaining];
    }
    ```

=== "C#"

    ```csharp title="Ten exports a day for each customer" linenums="1"
    file static class Api
    {
        public static async Task<object?> Main(G g)
        {
            var customer = g.Req.Body.GetString("customer");
            // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
            var quota = await g.Sys.System.RateLimit(new RateLimit($"export:{customer}", 10, 86400) { ThrowIfLimited = true });
            return new { exported = true, exportsLeftToday = quota.Remaining };
        }
    }
    ```

=== "Go"

    ```go title="Ten exports a day for each customer" linenums="1"
    package code

    import "apimaker/am"

    func Main(g *am.G) (any, error) {
    	customer := g.Req.Body().String("customer")
    	// The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
    	quota, err := g.Sys.System.RateLimit(am.RateLimit{Key: "export:" + customer, MaxCalls: 10, WindowSeconds: 86400, ThrowIfLimited: true})
    	if err != nil {
    		return nil, err
    	}
    	return am.M{"exported": true, "exportsLeftToday": quota.Remaining}, nil
    }
    ```

=== "Rust"

    ```rust title="Ten exports a day for each customer" linenums="1"
    use am::{Errors, G, RateLimit, Value, json};

    pub fn main(g: &mut G) -> Result<Value, Errors> {
        let customer = g.req.body()["customer"].as_str().unwrap_or_default().to_owned();
        // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
        let quota = g.sys.system.rate_limit(RateLimit::new(format!("export:{customer}"), 10, 86400.0).throw_if_limited(true))?;
        Ok(json!({ "exported": true, "exportsLeftToday": quota.remaining }))
    }
    ```

=== "Java"

    ```java title="Ten exports a day for each customer" linenums="1"
    import am.G;
    import am.Quota;
    import am.RateLimit;
    import java.util.Map;

    class Api {
        static Object main(G g) {
            String customer = g.req.getBody().getString("customer");
            // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
            Quota quota = g.sys.system.rateLimit(new RateLimit("export:" + customer, 10, 86400).throwIfLimited(true));
            return Map.of("exported", true, "exportsLeftToday", quota.getRemaining());
        }
    }
    ```

=== "Kotlin"

    ```kotlin title="Ten exports a day for each customer" linenums="1"
    import am.G
    import am.RateLimit

    fun main(g: G): Any? {
        val customer = g.req.body.getString("customer")
        // The eleventh export of the day is answered 429, with Retry-After : on every server, in every runner.
        val quota = g.sys.system.rateLimit(RateLimit("export:$customer", 10, 86400.0).throwIfLimited(true))
        return mapOf("exported" to true, "exportsLeftToday" to quota.remaining)
    }
    ```

### Look, forget, and a token bucket

`rateLimitStatus` says what is left without counting a call : for the page where a customer sees their exports. `resetRateLimit` forgets a count : after a customer bought more, after a person proved who they are. A token bucket with a `cost` lets short bursts through and weighs the calls which cost more.

=== "TypeScript"

    ```typescript title="A customer bought more : today starts again" linenums="1"
    import * as T from 'types';

    async function main(g: T.IAMGlobal) {
        const customer = g.req.body.customer;
        const forgot = await g.sys.system.resetRateLimit(`export:${customer}`);
        const status = await g.sys.system.rateLimitStatus({ key: `export:${customer}`, maxCalls: 100, windowSeconds: 86400 });
        // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
        const ai = await g.sys.system.rateLimit({ key: `ai:${customer}`, maxCalls: 60, windowSeconds: 60, algorithm: T.ERateLimitAlgorithm.tokenBucket, burst: 10, cost: 3 });
        return { forgot, exportsLeft: status.remaining, aiAllowed: ai.allowed, aiRetryAfter: ai.retryAfterSeconds };
    }
    module.exports = main;
    ```

=== "Python"

    ```python title="A customer bought more : today starts again" linenums="1"
    from am import G


    async def main(g: G):
        customer = g.req.body.customer
        forgot = await g.sys.system.reset_rate_limit(f'export:{customer}')
        status = await g.sys.system.rate_limit_status(f'export:{customer}', 100, 86400)
        # An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
        ai = await g.sys.system.rate_limit(f'ai:{customer}', 60, 60, algorithm='tokenBucket', burst=10, cost=3)
        return {'forgot': forgot, 'exportsLeft': status.remaining, 'aiAllowed': ai.allowed, 'aiRetryAfter': ai.retry_after_seconds}
    ```

=== "PHP"

    ```php title="A customer bought more : today starts again" linenums="1"
    <?php
    function main(AmG $g)
    {
        $customer = $g->req->body->customer;
        $forgot = $g->sys->system->resetRateLimit("export:{$customer}");
        $status = $g->sys->system->rateLimitStatus("export:{$customer}", 100, 86400);
        // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
        $ai = $g->sys->system->rateLimit("ai:{$customer}", 60, 60, algorithm: 'tokenBucket', burst: 10, cost: 3);
        return ['forgot' => $forgot, 'exportsLeft' => $status->remaining, 'aiAllowed' => $ai->allowed, 'aiRetryAfter' => $ai->retryAfterSeconds];
    }
    ```

=== "C#"

    ```csharp title="A customer bought more : today starts again" linenums="1"
    file static class Api
    {
        public static async Task<object?> Main(G g)
        {
            var customer = g.Req.Body.GetString("customer");
            var forgot = await g.Sys.System.ResetRateLimit($"export:{customer}");
            var status = await g.Sys.System.RateLimitStatus(new RateLimit($"export:{customer}", 100, 86400));
            // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
            var ai = await g.Sys.System.RateLimit(new RateLimit($"ai:{customer}", 60, 60) { Algorithm = "tokenBucket", Burst = 10, Cost = 3 });
            return new { forgot, exportsLeft = status.Remaining, aiAllowed = ai.Allowed, aiRetryAfter = ai.RetryAfterSeconds };
        }
    }
    ```

=== "Go"

    ```go title="A customer bought more : today starts again" linenums="1"
    package code

    import "apimaker/am"

    func Main(g *am.G) (any, error) {
    	customer := g.Req.Body().String("customer")
    	forgot, err := g.Sys.System.ResetRateLimit("export:" + customer)
    	if err != nil {
    		return nil, err
    	}
    	status, err := g.Sys.System.RateLimitStatus(am.RateLimit{Key: "export:" + customer, MaxCalls: 100, WindowSeconds: 86400})
    	if err != nil {
    		return nil, err
    	}
    	// An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
    	ai, err := g.Sys.System.RateLimit(am.RateLimit{Key: "ai:" + customer, MaxCalls: 60, WindowSeconds: 60, Algorithm: "tokenBucket", Burst: 10, Cost: 3})
    	if err != nil {
    		return nil, err
    	}
    	return am.M{"forgot": forgot, "exportsLeft": status.Remaining, "aiAllowed": ai.Allowed, "aiRetryAfter": ai.RetryAfterSeconds}, nil
    }
    ```

=== "Rust"

    ```rust title="A customer bought more : today starts again" linenums="1"
    use am::{Errors, G, RateLimit, Value, json};

    pub fn main(g: &mut G) -> Result<Value, Errors> {
        let customer = g.req.body()["customer"].as_str().unwrap_or_default().to_owned();
        let forgot = g.sys.system.reset_rate_limit(&format!("export:{customer}"))?;
        let status = g.sys.system.rate_limit_status(RateLimit::new(format!("export:{customer}"), 100, 86400.0))?;
        // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
        let ai = g.sys.system.rate_limit(RateLimit::new(format!("ai:{customer}"), 60, 60.0).algorithm("tokenBucket").burst(10).cost(3))?;
        Ok(json!({ "forgot": forgot, "exportsLeft": status.remaining, "aiAllowed": ai.allowed, "aiRetryAfter": ai.retry_after_seconds }))
    }
    ```

=== "Java"

    ```java title="A customer bought more : today starts again" linenums="1"
    import am.G;
    import am.Quota;
    import am.RateLimit;
    import java.util.Map;

    class Api {
        static Object main(G g) {
            String customer = g.req.getBody().getString("customer");
            boolean forgot = g.sys.system.resetRateLimit("export:" + customer);
            Quota status = g.sys.system.rateLimitStatus(new RateLimit("export:" + customer, 100, 86400));
            // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
            Quota ai = g.sys.system.rateLimit(new RateLimit("ai:" + customer, 60, 60).algorithm("tokenBucket").burst(10).cost(3));
            return Map.of("forgot", forgot, "exportsLeft", status.getRemaining(), "aiAllowed", ai.isAllowed(), "aiRetryAfter", ai.getRetryAfterSeconds());
        }
    }
    ```

=== "Kotlin"

    ```kotlin title="A customer bought more : today starts again" linenums="1"
    import am.G
    import am.RateLimit

    fun main(g: G): Any? {
        val customer = g.req.body.getString("customer")
        val forgot = g.sys.system.resetRateLimit("export:$customer")
        val status = g.sys.system.rateLimitStatus(RateLimit("export:$customer", 100, 86400.0))
        // An answer of the AI service costs three tokens of a bucket of ten, filled again at sixty a minute.
        val ai = g.sys.system.rateLimit(RateLimit("ai:$customer", 60, 60.0).algorithm("tokenBucket").burst(10).cost(3))
        return mapOf("forgot" to forgot, "exportsLeft" to status.remaining, "aiAllowed" to ai.isAllowed, "aiRetryAfter" to ai.retryAfterSeconds)
    }
    ```

## The answers

Every answer of a counted call says what is left of the limit the caller meets first (`sendHeaders` in Settings turns them off) :

```http title="A call which passes"
HTTP/1.1 200 OK
RateLimit-Limit: 100
RateLimit-Remaining: 41
RateLimit-Reset: 2280
RateLimit-Policy: 100;w=86400
Cache-Control: no-store
```

A call one too many is refused with `429`, the rule in words and when to come back :

```json title="429 Too Many Requests · Retry-After: 2280"
{
  "success": false,
  "statusCode": 429,
  "errors": [{
    "code": 429,
    "message": "Too many calls : plan free allows 100 calls per day for each end user. Try again in 2280 seconds.",
    "rule": "plan free",
    "retryAfterSeconds": 2280
  }]
}
```

A blocked caller is refused with `403`. A cache in front of the server (a CDN, Cloudflare "Cache Everything", a proxy) never keeps either : both carry `Cache-Control: no-store`. A `429` is logged and counted in [Analytics](/v4/docs/logs/logs-and-dashboards.html) like any other refused call. The texts are messages `AM_00126` and `AM_00127` : translate them in [Internationalization](/v4/docs/i18/i18.html).

## Across servers, containers and runners

- **No call waits.** Each server decides a call in its own memory : the check of a limit is a lookup, never a round trip to Redis. A call is checked against all its limits first, then counted for all of them, or for none : a call one limit refuses uses up none of the others. On one server the count is exact, however many calls arrive at once.
- **One count for every server.** In the background, each server adds what it counted to the Redis of the installation and reads what the others counted : one round trip for a whole batch of calls. A server alone sends once a second. With other servers it sends every 50 ms, and at once when it meets a caller it did not count lately. It also reads again the counts of callers the other servers count too, ever less often while they stay away : when such a caller comes back, its calls on the other servers are known. Redis also keeps the counts over a restart.
- **What a caller can gain** by spreading its calls over several servers at the same moment : the calls of the last fraction of a second on the other servers, and the first call on a server which never saw it. Two hundred calls fired at once at two servers can pass up to the limit on each server before the servers hear of each other, and none passes after. A caller who goes from server to server slowly, through a load balancer which takes turns, gets its limit too, give or take one call in its first round. For a limit which must be exact to the call across servers (a paid quota), count it in code with `g.sys.system.rateLimit` : it asks Redis for every call, as a lock does.
- **One configuration.** A row of the plans or of the rules written through API Maker (the page, an API of the table, `g.sys.db` from code) is told to every server : the very next call follows it. A row written with SQL of your own shows within **Read the tables again** (30 seconds by default). A read which fails keeps what was read before.
- **Without Redis**, or while it does not answer, each server counts for itself : the limit then holds per server, so the real limit becomes the limit times the servers. No caller is refused wrongly, and the counts are sent once Redis answers again.
- **Across regions** with a Redis each, every region counts alone.

## Behind Cloudflare

Behind the orange cloud of Cloudflare, every call reaches the server from a few addresses of Cloudflare : per address limits, the guard and the throttle of the sign in would count Cloudflare itself. The root user tells the server in **Deployment settings → Rate Limits & Cloudflare** :

| Setting | What it does |
|---|---|
| **Behind Cloudflare** | The caller is the address Cloudflare writes into `CF-Connecting-IP`, believed only from the [ranges of Cloudflare](https://www.cloudflare.com/ips/) (built in, read again every day). |
| **Way in : Proxy** | Cloudflare reaches the server, maybe through nginx or Caddy of the same machine : the address is found in `x-forwarded-for`, from the right, past the hops of Cloudflare and of the machine. |
| **Way in : Tunnel** | `cloudflared` on the machine, and the port of the server open to nobody else : `CF-Connecting-IP` is believed from the machine itself. |
| **Only through Cloudflare** | An API call which did not come through Cloudflare is refused (403). The admin panel stays open. |
| **Secret header** | A header Cloudflare adds to every request (a Transform Rule of your zone) : an API call without it is refused. |
| **Trusted proxies** | Load balancers of your own whose `x-forwarded-for` is believed. |
| **IPv6 network** | The bits an IPv6 caller is counted by : 64 by default. |

!!! warning "Proxy or tunnel"
    nginx and Caddy reach the server from the machine too. In **Proxy** mode `CF-Connecting-IP` is not believed from them : a caller who reaches nginx directly could send a new made-up address with each call and pass every per address limit. Choose **Tunnel** only when the port of the server is closed to everybody but `cloudflared`.

**The range check alone can be gone around.** Any zone of Cloudflare can send calls to your server from the same ranges, past the firewall and the rate rules of your zone. Close it one of three ways :

1. **The secret header** : in Cloudflare, *Rules → Transform Rules → Modify Request Header → Set static*, the header `x-origin-secret` with a long random value (**Generate** makes one) ; the same name and value in the settings.
2. **Authenticated Origin Pulls** (mTLS), checked in nginx or Caddy.
3. **Cloudflare Tunnel**, with the port of the server firewalled.

And let only Cloudflare reach port 443 (`ufw allow from <range> to any port 443` for each range) : a refused call then costs no TLS work at all.

| What you want | A change on the Cloudflare side? |
|---|---|
| The real address of callers ; per address, per user and per plan limits ; the headers ; the 429s | No : turn **Behind Cloudflare** on. |
| An origin nobody goes around | Yes : the Transform Rule of the secret header, or Authenticated Origin Pulls, or a tunnel. |
| Floods stopped before they reach the server | Yes : a rate limiting rule of Cloudflare. |

- **Who does what.** A rate rule of Cloudflare stops floods per address at the edge, before they cost the server anything. API Maker limits what Cloudflare can not see : the end user, the plan, the tenant, the fields of the body, the cost of a call.
- **On the Free plan** of Cloudflare (about one rate rule, by address only) keep the guard of the installation on.
- **A 429 of Cloudflare** has its own HTML body : give its rule a custom JSON answer like `{"success":false,"statusCode":429,"errors":[{"code":429,"message":"Too many calls."}]}` so your apps read one shape.
- **Settings of a zone which change the counts** : "Cache Everything" on API paths (a cached answer is no call), and "Pseudo IPv4 : Overwrite headers" (the logs show a made-up IPv4).

## The guard of the installation

The root user can count every address of every account before the body of a call is read : **Deployment settings → Rate Limits & Cloudflare → Calls per address**. It is a cheap shield against floods, with no read of the database ; `0` turns it off. The plans of the accounts come after it.

## Security

API users and end users must never write the tables of the rate limits, or the plan columns of the users : a caller who can would give itself another plan, take its own block away, or allow itself everything. The [APIs security report](/v4/docs/apis-security/api-security-report.html) finds a group which may write them (`RATE_LIMIT_TABLE_WRITABLE`) and revokes those APIs in one click. Change plans from the Rate Limits page, from your own back office, or from code which checks who may change them.

A row a call would not use (a limit of 0, a part of `count_by` nobody knows, an algorithm which is none) is left out and shown on **Activity** : it never fails a call.

## Related

- [Locks](/v4/docs/features/locks.html) : one run at a time, on every server.
- [APIs security report](/v4/docs/apis-security/api-security-report.html).
- [Automatic caching](/v4/docs/features/automatic-caching.html) : a cached answer is a call too.
