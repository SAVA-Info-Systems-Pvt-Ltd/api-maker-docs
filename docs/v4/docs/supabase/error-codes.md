---
title: "Supabase Error Codes: PGRST116, 42501, 23505"
description: "Paste a Supabase error and see what it means and how to fix it: PGRST116, PGRST125, PGRST205, RLS 42501, InvalidJWT exp claim, Auth, Storage, functions."
keywords: supabase error codes, error sending confirmation email, database error saving new user, email rate limit exceeded, PGRST116, PGRST123, PGRST125, invalid path specified in request url, InvalidJWT, exp claim timestamp check failed, jwt expired, PGRST205, PGRST204, PGRST200, PGRST201, PGRST202, PGRST301, 42501, new row violates row-level security policy, 23505, invalid login credentials, otp_expired, no api key found in request, supabase storage error, WORKER_ERROR, BOOT_ERROR, api maker
---

# Supabase error codes

What the errors of Supabase mean, and how to fix each one. API Maker answers with the same codes, the same messages and the same statuses, so the fixes are the same on both.

!!! abstract "In short"
    - **`PGRST…`** comes from the REST API : the request, or the schema it knows.
    - **Five characters, such as `42501` or `23505`**, come from PostgreSQL : a policy, a right, a constraint.
    - **Words, such as `invalid_credentials`**, come from Auth.
    - Storage answers `statusCode`, `error`, `message` and `code`. Edge Functions answer `code` and `message`.

--8<-- "docs/v4/common/error-finder.html"

In supabase-js, the code is in `error.code` :

```ts
const { data, error } = await supabase.from('labels').insert({ name: 'bug' })
if (error) console.log(error.code, error.message, error.details, error.hint)
```

## The ones people meet most { #most }

### PGRST116 : Cannot coerce the result to a single JSON object { #pgrst116 }

Status `406`. `.single()` wants exactly one row, and the query found none, or several. `details` says how many : `The result contains 0 rows`.

- No row is fine for you ? Use `.maybeSingle()` : `data` is `null` then.
- The row is there, but you get 0 rows : a policy hides it. Look at the `select` policy of the table, and at who is signed in.
- Several rows : add a filter, or `.limit(1)`.

### 42501 : new row violates row-level security policy { #42501 }

Status `403` for a signed-in user, `401` for a visitor. PostgreSQL refused the write, or the caller has no right on the table.

- **`new row violates row-level security policy for table "…"`** : no `insert` or `update` policy lets this row in. Its `with check` must be true for the new row :

```sql
create policy "Own rows" on public.tasks
  for insert to authenticated with check (owner = (select auth.uid()));
```

- The same message after `.insert(…).select()` : the insert passed, but no `select` policy shows the row back. Add one, or leave `.select()` out.
- **`permission denied for table …`** : the role has no grant. `grant select, insert on public.tasks to authenticated;`
- On a server, use the secret key : it passes the policies. Never in a browser.

### 23505 : duplicate key value violates unique constraint { #23505 }

Status `409`. A row with this value is there already. `details` names the column : `Key (name)=(bug) already exists.`

- Update it instead : `.upsert(row, { onConflict: 'name' })`.
- The key is an `id` which the database numbers itself : the sequence is behind after a manual import. Set it : `select setval(pg_get_serial_sequence('public.tasks', 'id'), max(id)) from public.tasks;`

### PGRST205 : Could not find the table in the schema cache { #pgrst205 }

Status `404`. The REST API does not know this table : **`Could not find the table '…' in the schema cache`**.

- Look at the name and at the schema : `supabase.schema('reporting').from(…)` for another schema than `public`.
- The schema must be exposed : `[api] schemas` of `config.toml`.
- You made the table a moment ago ? Ask for a new reading : `notify pgrst, 'reload schema';`

### PGRST204 : Could not find the column in the schema cache { #pgrst204 }

Status `400`, **`Could not find the '…' column of '…' in the schema cache`**. The body has a key which is no column of the table. Look at its name, and at its capitals : `createdAt` is not `created_at`. After a migration : `notify pgrst, 'reload schema';`

### Invalid API key, No API key found in request { #api-key }

Status `401`, from the gateway. The header `apikey` is missing, or its key is another project's.

- Give `createClient` the URL and the key of the same project. A key of your computer does not work on your server.
- Calls without supabase-js need the header too : `apikey: sb_publishable_…`.

### Invalid login credentials { #invalid-credentials }

Auth, status `400`, `invalid_credentials`. No such user, or a wrong password : Auth does not say which, on purpose. A user who signed up with Google has no password : let them sign in with Google, or set one with a recovery mail.

### Database error saving new user { #saving-new-user }

Auth, status `500`, `unexpected_failure`. The sign-up reached your database, and something there refused the row. Nearly always it is your own trigger on `auth.users`, the one which writes a profile. When it fails, the whole sign-up is undone.

Which column got nothing ? A person who signs in by phone has no mail. One who comes by Google has no name from your form. So give each column of the profile a value for every way in :

```sql
create or replace function public.handle_new_user() returns trigger
  language plpgsql security definer set search_path = ''
as $$
begin
  insert into public.profiles (id, name)
  values (new.id, coalesce(new.raw_user_meta_data ->> 'name', split_part(new.email, '@', 1), '+' || new.phone, 'New user'));
  return new;
end $$;
```

- `security definer` : Auth may not write into your tables. The function may, with the rights of its owner.
- `set search_path = ''` : then every table needs its schema, such as `public.profiles`.
- The real reason is in the log of PostgreSQL. On API Maker : `npx api-maker logs` shows it beside the message (`why=null value in column "name" …`).

### Edge Function returned a non-2xx status code { #non-2xx }

supabase-js, `FunctionsHttpError`. Your function was reached, and it answered 400 or more. supabase-js does not read the answer for you. It is in `error.context` :

```ts
import { FunctionsHttpError } from '@supabase/supabase-js'

const { data, error } = await supabase.functions.invoke('page-price', { body: { url } })
if (error instanceof FunctionsHttpError) {
  console.log(error.context.status, await error.context.json())      // 404 { error: 'No product on this page' }
}
```

- `404` and `Function not found` : look at the name. Is the function deployed ?
- `401` : [the token](#functions) is missing or too old.
- `500`, `WORKER_ERROR` : your code threw. Its log has the line.

`Failed to send a request to the Edge Function` is another thing : no answer came at all. The address is wrong, the server is off, or the browser stopped the call, because the function does not let your site in ([CORS](functions.md#cors)).

### "exp" claim timestamp check failed (InvalidJWT) { #invalid-jwt }

Storage, HTTP status `400`. The token is past the time in its `exp` claim. Which token, `error` says :

```json
{ "statusCode": "400", "error": "InvalidJWT", "message": "\"exp\" claim timestamp check failed" }
```

- **`InvalidJWT`** : a signed URL is too old. Make a new one with `createSignedUrl(path, seconds)`, and give it more seconds. Do not store a signed URL in a table : store the path, and sign it when somebody asks :

```ts
// In the table : 1/offer-printer.txt. The link is made for this reader, now, for an hour
const { data } = await supabase.storage.from('documents').createSignedUrl(row.path, 60 * 60)
```

- **`Unauthorized`** : the session of the user ended. `supabase.auth.refreshSession()`, or sign in again. On a server, make one client for each request, so an old session is never kept.
- **Every token is refused at once** : the clock of the server is wrong. `date -u` must show the right time.

The REST API says the same thing in other words : `JWT expired`, code `PGRST303`, status `401`.

### PGRST125 : Invalid path specified in request URL { #pgrst125 }

Status `404`. The address has more after `/rest/v1/` than the name of a table.

- **`createClient` got the wrong URL.** Give it the address of the project alone, `https://<project>.supabase.co`. With `/rest/v1` at its end, every call goes to `/rest/v1/rest/v1/<table>`.
- A row by its id is a filter, not a path : `/rest/v1/tasks?id=eq.7`, never `/rest/v1/tasks/7`.
- A function is at `/rest/v1/rpc/<name>`. A table of another schema keeps its short name, and the schema goes in the header `Accept-Profile`, or `Content-Profile` for a write.

## Database REST : PGRST… { #rest }

<div class="am-says" markdown>

| Code | Status | It says | What to do |
|---|---|---|---|
| `PGRST000` | 503 | The database does not answer | Is PostgreSQL running ? On API Maker, `npx api-maker doctor` says what is wrong |
| `PGRST002` | 503 | The schema could not be read | The database answers, but its schema can not be read : look at its log |
| `PGRST100` | 400 | `failed to parse filter (…)` | The query string is wrong : an unknown operator, a missing point. `details` shows the place |
| `PGRST101` | 405 | Cannot use this method on RPC | Functions take `GET` and `POST` only |
| `PGRST102` | 400 | The body is no JSON, or not the JSON this call takes | Send an object, or a list of objects with the same keys |
| `PGRST106` | 406 | `Invalid schema: …`, in older versions `The schema must be one of the following: …` | Add the schema to `[api] schemas`. `hint` lists the ones which are exposed |
| `PGRST107` | 406 | `None of these media types are available: …` | Ask for JSON or CSV in `Accept` |
| `PGRST116` | 406 | Cannot coerce the result to a single JSON object | [Above](#pgrst116) |
| `PGRST117` | 405 | Unsupported HTTP method | Use `GET`, `POST`, `PATCH`, `PUT` or `DELETE` |
| `PGRST119` | 400 | `A spread operation on '…' is not possible` | `...table(…)` works toward one row, not toward a list |
| `PGRST123` | 400 | Use of aggregate functions is not allowed | `sum()`, `avg()` and the others are off : [turn them on](rest.md#aggregates) |
| `PGRST124` | 400 | Query result exceeds max-affected preference constraint | Your `maxAffected()` stopped a write on too many rows : look at the filter |
| `PGRST125` | 404 | Invalid path specified in request URL | [Above](#pgrst125) |
| `PGRST127` | 400 | Feature not implemented | An aggregate inside `...table(…)` of a list. Leave the `...` out |
| `PGRST200` | 400 | `Could not find a relationship between '…' and '…' in the schema cache` | There is no foreign key between the two tables : add one, then `notify pgrst, 'reload schema';` |
| `PGRST201` | 300 | More than one relationship was found | Name the foreign key : `profiles!tasks_assignee_id_fkey(username)`. `hint` lists them |
| `PGRST202` | 404 | `Could not find the function …` | The name, or the names of the arguments, are not the ones of the function |
| `PGRST203` | 300 | Could not choose the best candidate function | Two functions have this name : give one another name, or other argument names |
| `PGRST204` | 400 | `Could not find the '…' column` | [Above](#pgrst204) |
| `PGRST205` | 404 | `Could not find the table '…'` | [Above](#pgrst205) |
| `PGRST301` | 401 | `Expected 3 parts in JWT; got 1`, `No suitable key or wrong key type` | The token is no JWT of this project, or it was changed |
| `PGRST303` | 401 | `JWT expired`, and other words about the claims of the JWT | It expired more than 30 seconds ago, or it is not valid yet. `supabase.auth.refreshSession()`, or sign in again |

</div>

## PostgreSQL : five characters { #postgresql }

<div class="am-says" markdown>

| Code | Status | It says | What to do |
|---|---|---|---|
| `23502` | 400 | `null value in column "…" of relation "…" violates not-null constraint` | A column which may not be null got no value. Send it, or give the column a default |
| `23503` | 409 | `insert or update on table "…" violates foreign key constraint "…"` | The row points at a row which is not there. Write that one first |
| `23503` | 409 | `update or delete on table "…" violates foreign key constraint "…" on table "…"` | Other rows still point at this one. Delete them first, or make the foreign key `on delete cascade` |
| `23505` | 409 | `duplicate key value violates unique constraint "…"` | [Above](#23505) |
| `23514` | 400 | `new row for relation "…" violates check constraint "…"` | A `check` of the table said no. Its name is in the message : `select pg_get_constraintdef(oid) from pg_constraint where conname = '…';` shows the rule |
| `21000` | 400 | `DELETE requires a WHERE clause`, `UPDATE requires a WHERE clause` | A write without a filter is refused, so nobody empties a table by mistake. Add `.eq(…)`. You mean every row ? `.gte('id', 0)` |
| `21000` | 500 | `ON CONFLICT DO UPDATE command cannot affect row a second time` | One `upsert()` got the same key twice. Leave the double rows out |
| `22001` | 400 | `value too long for type character varying(…)` | The text is longer than its column. Shorten it, or make the column `text` |
| `22003` | 400 | `value "…" is out of range for type …` | The number is too big for its column. Use `bigint` or `numeric` |
| `22007` | 400 | `invalid input syntax for type date: "…"` | Send dates as `2026-12-31`, times as `2026-12-31T18:30:00Z` |
| `22P02` | 400 | `invalid input syntax for type uuid: "…"` (or `bigint`, `json`…) | The text is no value of this type. Often it is the word `undefined` : the variable was not set yet |
| `25006` | 405 | `cannot execute INSERT in a read-only transaction` | `rpc(…, { get: true })` calls only functions which read. Leave `get` out |
| `42501` | 401, 403 | `new row violates row-level security policy for table "…"`, `permission denied for table …` | [Above](#42501) |
| `42703` | 400 | `column … does not exist` | Look at its name. `hint` often has the right one : `Perhaps you meant to reference the column "tasks.title"` |
| `42883` | 404 | `function … does not exist` | No such function, or no such operator for these types. Add a cast, or look at the arguments |
| `42P01` | 404 | `relation "…" does not exist` | No such table, inside a view or a function. A migration is missing (`supabase migration list`), or the function has `search_path = ''` and the table needs its schema : `public.tasks` |
| `42P10` | 400 | `there is no unique or exclusion constraint matching the ON CONFLICT specification` | `onConflict` of `upsert()` names columns without a `unique` constraint. Add one : `alter table labels add unique (name);` |
| `42P17` | 500 | `infinite recursion detected in policy for relation "…"` | A policy reads its own table. Put that query into a `security definer` function, and call it in the policy : [an example](policies.md#examples) |
| `428C9` | 400 | `cannot insert a non-DEFAULT value into column "…"` | The database makes this value itself : an identity, or a generated column. Leave it out of the row |
| `57014` | 500 | `canceling statement due to statement timeout` | The query took too long : 3 seconds for a visitor, 8 for a signed-in user, by the settings of the roles. Add an index, or ask for fewer rows |
| `P0001` | 400 | Your own words | A function said `raise exception`. `details` and `hint` are the ones it gave |
| `PT402`, `PT…` | The number | Your own words | A function said `raise sqlstate 'PT402'` : the status is the number after `PT` |

</div>

## Auth { #auth }

<div class="am-says" markdown>

| Code | Status | It says | What to do |
|---|---|---|---|
| `invalid_credentials` | 400 | `Invalid login credentials` | [Above](#invalid-credentials) |
| `email_not_confirmed` | 400 | `Email not confirmed` | The user did not open the confirmation mail. Send it again : `supabase.auth.resend({ type: 'signup', email })` |
| `user_already_exists` | 422 | `User already registered` | This address has an account. Sign in |
| `email_exists`, `phone_exists` | 422 | `A user with this email address has already been registered` | Another account has it. Use another one |
| `weak_password` | 422 | `Password should be at least … characters`, `Password should contain at least one character of each…` | Shorter than `minimum_password_length`, or against `password_requirements` |
| `captcha_failed` | 400 | `captcha protection: request disallowed (…)` | `[auth.captcha]` is on : send `options: { captchaToken }` with each sign-up, sign-in and mail. A token is good once |
| `over_request_rate_limit` | 429 | `Request rate limit reached` | One address asked too often : `[auth.rate_limit]`. Wait some minutes. When everybody gets it, the web server in front does not say who asks : [the header it must send](production.md#limit) |
| `reauthentication_needed` | 400 | `Password update requires reauthentication` | `secure_password_change` is on, and the sign-in is older than a day : `reauthenticate()`, then `updateUser({ password, nonce })` |
| `current_password_required`, `current_password_invalid` | 400 | `Current password required when setting new password.` | `require_current_password` is on : `updateUser({ password, current_password })` |
| `session_expired` | 400 | `Invalid Refresh Token: Session Expired` | `[auth.sessions]` ended the session. Sign in again |
| `same_password` | 422 | `New password should be different from the old password` | Ask for another one |
| `otp_expired` | 403 | `Token has expired or is invalid`, `Email link is invalid or has expired` | The code or the link is too old, was used, or a newer one was sent. Ask for a new one. Some mail programs open links themselves : use the code |
| `over_email_send_rate_limit` | 429 | `For security purposes, you can only request this after … seconds`, `email rate limit exceeded` | Too many mails to one address : wait the seconds of the message. On supabase.com also more than its 2 mails an hour without your own provider : set your own |
| `over_sms_send_rate_limit` | 429 | `For security purposes, you can only request this after … seconds` | Too many SMS to one number. Wait the seconds of the message |
| `validation_failed` | 400 | `Unsupported provider: provider is not enabled` | Google, GitHub or the other one is off. Turn it on : `[auth.external.google] enabled = true`, with its `client_id` and `secret` |
| `validation_failed` | 400 | `Unable to validate email address: invalid format` | The text is no mail address. Look for spaces and for an empty field |
| No code | 400 | `Auth session missing!` | supabase-js asked nobody : it has no session. Sign in first. On a server, the client must get the cookies of the request, as `@supabase/ssr` does it |
| `unexpected_failure` | 500 | `Database error saving new user` | [Above](#saving-new-user) |
| `unexpected_failure` | 500 | `Error sending confirmation email` (or `Error sending recovery email`, `Error sending magic link email`…) | The mail could not go out : the provider refused it, or none is set. Look at the key of the provider, and at the sender address. On API Maker : [your own provider](mail.md#production), `npx api-maker hook list`, and the log |
| No code, the words of your function | 502 | Such as `Resend did not take the message` | The function of your Send Email or Send SMS hook could not send it. Its log says why. On API Maker, `npx api-maker doctor` names a missing key |
| `unexpected_failure` | 500 | `Unable to get SMS provider` | Nobody sends the SMS. Set [an SMS provider](mail.md#production) |
| `email_address_not_authorized` | 400 | `Email address "…" cannot be used as it is not authorized` | supabase.com's own mail server writes to the members of your team only. Set your own provider there. API Maker has no such rule |
| `phone_provider_disabled` | 400 | `Phone signups are disabled`, `Phone logins are disabled` | Sign-in by phone is off. `[auth.sms] enabled = true`, and an SMS provider |
| `signup_disabled` | 422 | `Signups not allowed for this instance` | `[auth] enable_signup = false`. Set it to `true`, or let an admin make the accounts |
| `email_provider_disabled`, `anonymous_provider_disabled` | 422, 400 | `Email logins are disabled`, `Email signups are disabled`, `Anonymous sign-ins are disabled` | This way in is off : `[auth.email]`, or `[auth] enable_anonymous_sign_ins`, of `config.toml` |
| `otp_disabled` | 422 | `Signups not allowed for otp` | `shouldCreateUser: false`, and there is no such user. Let them sign up first |
| `refresh_token_not_found` | 400 | `Invalid Refresh Token: Refresh Token Not Found` | The session ended, or the browser has one of another project. `signOut()`, then sign in again |
| `refresh_token_already_used` | 400 | `Invalid Refresh Token: Already Used` | Two servers or tabs used one refresh token. On a server, keep the new token after each refresh, and make one client for each request |
| `session_not_found` | 403 | `Session from session_id claim in JWT does not exist` | The user signed out, or was signed out. Sign in again |
| `bad_jwt` | 403 | `invalid JWT: unable to parse or verify signature, …` | The token is no token of this project, or it is too old. Look at the URL and the key of the client |
| `no_authorization` | 401 | `This endpoint requires a valid Bearer token` | The call needs the token of a user. Sign in first |
| `not_admin` | 403 | `User not allowed` | `auth.admin` with the publishable key. Use the secret key, on a server |
| `bad_oauth_state`, `bad_oauth_callback` | 400 | `OAuth state not found or expired`, `OAuth state parameter missing` | The browser came back without what it left with. The callback at the provider must be `<your API>/auth/v1/callback` |
| `bad_code_verifier` | 400 | `code challenge does not match previously saved code verifier` | The sign-in began in one browser and ended in another. Finish it in the same browser |
| `flow_state_not_found`, `flow_state_expired` | 404, 422 | `invalid flow state, no valid flow state found`, `invalid flow state, flow state has expired` | The code of the address was used already, or it is older than 5 minutes. Start the sign-in again |
| `identity_already_exists` | 422 | `Identity is already linked to another user` | This Google or GitHub account belongs to another user. Unlink it there first |
| `mfa_verification_failed` | 422 | `Invalid TOTP code entered` | Wrong code of the second factor. Look at the clock of the phone |
| `insufficient_aal` | 401, 403 | `AAL2 required to enroll a new factor` | The call needs the second factor : `mfa.challengeAndVerify()` first |
| `hook_timeout`, `hook_timeout_after_retry` | 422 | `Failed to reach hook within maximum time of … seconds`, `Failed to reach hook after maximum retries` | A hook of Auth did not answer in time, or not at all. Look at your function or at its address. `npx api-maker hook list` on API Maker |
| `hook_payload_invalid_content_type` | 400 | `Invalid JSON response. Received content-type: …` | A hook answered something which is no JSON. Answer with `Content-Type: application/json` |
| `user_banned` | 400, 403 | `User is banned` | An admin banned the user : `updateUserById(id, { ban_duration: 'none' })` lets them in again |
| `user_not_found` | 404 | `User not found` | No user with this ID |

</div>

## Storage { #storage }

Storage answers the status `400` for most errors, with the real one in `statusCode`.

<div class="am-says" markdown>

| `code` | `statusCode` | Message | What to do |
|---|---|---|---|
| `NoSuchKey` | 404 | Object not found | The path is wrong, the file is gone, or no `select` policy shows it. A private bucket has no public URL : use `createSignedUrl()` |
| `NoSuchBucket` | 404 | Bucket not found | Look at the name of the bucket. On Supabase, the public URL of a private bucket answers this too |
| `AccessDenied` | 403 | new row violates row-level security policy | No policy of `storage.objects` lets this caller write there. With `upsert: true`, it needs `select` and `update` too |
| `KeyAlreadyExists` | 409 | The resource already exists | `upsert: true`, or another name |
| `EntityTooLarge` | 413 | The object exceeded the maximum allowed size | The limit of the bucket, or the one of the project |
| `InvalidMimeType` | 415 | `mime type … is not supported` | `allowedMimeTypes` of the bucket, and `contentType` of the upload |
| `InvalidKey` | 400 | The object name is invalid | A name such as `../x`. On Supabase, also one with an emoji or a `#` |
| `InvalidJWT` | 400 | `"exp" claim timestamp check failed` | The signed URL is too old : [above](#invalid-jwt) |

</div>

```sql
-- A policy which lets each user write into a folder of their own
create policy "Own folder" on storage.objects for insert to authenticated
  with check (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
```

## Edge Functions { #functions }

<div class="am-says" markdown>

| Code | Status | Why | What to do |
|---|---|---|---|
| `UNAUTHORIZED_NO_AUTH_HEADER` | 401 | No `Authorization` header, and the function checks JWTs | Sign in, or `verify_jwt = false` for this function |
| `UNAUTHORIZED_INVALID_JWT_FORMAT` | 401 | The header holds no JWT | `Authorization: Bearer <token>` |
| `UNAUTHORIZED_JWT` | 401 | The token (HS256) is not of this project, or too old | Refresh the session |
| `UNAUTHORIZED_ASYMMETRIC_JWT` | 401 | The token (ES256, RS256) is not signed by a key of the project or of a service of `[auth.third_party]`, or it is too old | Refresh the session ; for another service, look at its settings |
| `UNAUTHORIZED_UNSUPPORTED_TOKEN_ALGORITHM` | 401 | The token is signed with an algorithm the functions do not take (`HS512`, `none`…) | Sign it with HS256, ES256 or RS256 |
| `WORKER_ERROR` | 500 | Your code threw | Look at the log of the function |
| `BOOT_ERROR` | 503 | The function could not start | An import which is not there, a mistake of syntax |
| `WORKER_LIMIT` (on supabase.com `WORKER_RESOURCE_LIMIT`) | 546 | The function took too long, or too much memory | Answer first, and go on with `EdgeRuntime.waitUntil()` |
| `Function not found` | 404 | No function has this name | Look at the name in the URL |

</div>

A webhook of Stripe or GitHub sends no JWT : set `verify_jwt = false` for its function, and check the signature in the code.

## Still stuck ? { #stuck }

- Ask PostgreSQL as the user : `set local role authenticated; set local request.jwt.claims = '{"sub": "<user id>", "role": "authenticated"}';` inside a transaction, then your query.
- On API Maker, `npx api-maker logs` shows the log of the engine, and the page **Policies** of the panel shows every policy as PostgreSQL has it.
- The code has five characters and is not on this page ? [All 252 error codes of PostgreSQL](/v4/docs/databases/postgresql-error-codes.html), each with its HTTP status.
- The calls themselves : [supabase-js cheat sheet](supabase-js-cheat-sheet.md).

## As data { #data }

Every error of this page, one row for each code : [JSON](/data/supabase_error_codes.json) or [CSV](/data/supabase_error_codes.csv). Use it freely, with a link to this page ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). [All our datasets](https://apimaker.dev/datasets).

## Run Supabase's APIs on your own server

API Maker is a free, open source backend which answers these APIs, errors included. [Run a Supabase app on API Maker](index.md).
