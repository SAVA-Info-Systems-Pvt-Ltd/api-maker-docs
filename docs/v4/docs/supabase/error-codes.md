---
title: "Supabase Error Codes: PGRST116, 42501, 23505"
description: "What each Supabase error means and how to fix it: PostgREST (PGRST116, PGRST125, PGRST205), RLS 42501, InvalidJWT, Auth, Storage, Edge Functions."
keywords: supabase error codes, error sending confirmation email, email rate limit exceeded, PGRST116, PGRST123, PGRST125, invalid path specified in request url, InvalidJWT, exp claim timestamp check failed, jwt expired, PGRST205, PGRST204, PGRST200, PGRST201, PGRST202, PGRST301, 42501, new row violates row-level security policy, 23505, invalid login credentials, otp_expired, no api key found in request, supabase storage error, WORKER_ERROR, BOOT_ERROR, api maker
---

# Supabase error codes

What the errors of Supabase mean, and how to fix each one. API Maker answers with the same codes, the same messages and the same statuses, so the fixes are the same on both.

!!! abstract "In short"
    - **`PGRST…`** comes from the REST API : the request, or the schema it knows.
    - **Five characters, such as `42501` or `23505`**, come from PostgreSQL : a policy, a right, a constraint.
    - **Words, such as `invalid_credentials`**, come from Auth.
    - Storage answers `statusCode`, `error`, `message` and `code`. Edge Functions answer `code` and `message`.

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

Status `404`. The REST API does not know this table.

- Look at the name and at the schema : `supabase.schema('reporting').from(…)` for another schema than `public`.
- The schema must be exposed : `[api] schemas` of `config.toml`.
- You made the table a moment ago ? Ask for a new reading : `notify pgrst, 'reload schema';`

### PGRST204 : Could not find the column in the schema cache { #pgrst204 }

Status `400`. The body has a key which is no column of the table. Look at its name, and at its capitals : `createdAt` is not `created_at`. After a migration : `notify pgrst, 'reload schema';`

### Invalid API key, No API key found in request { #api-key }

Status `401`, from the gateway. The header `apikey` is missing, or its key is another project's.

- Give `createClient` the URL and the key of the same project. A key of your computer does not work on your server.
- Calls without supabase-js need the header too : `apikey: sb_publishable_…`.

### Invalid login credentials { #invalid-credentials }

Auth, status `400`, `invalid_credentials`. No such user, or a wrong password : Auth does not say which, on purpose. A user who signed up with Google has no password : let them sign in with Google, or set one with a recovery mail.

### "exp" claim timestamp check failed (InvalidJWT) { #invalid-jwt }

Storage, HTTP status `400`. The token is past the time in its `exp` claim. Which token, `error` says :

```json
{ "statusCode": "400", "error": "InvalidJWT", "message": "\"exp\" claim timestamp check failed" }
```

- **`InvalidJWT`** : a signed URL is too old. Make a new one with `createSignedUrl(path, seconds)`, and give it more seconds. Do not store a signed URL in a table : store the path, and sign it when somebody asks.
- **`Unauthorized`** : the session of the user ended. `supabase.auth.refreshSession()`, or sign in again. On a server, make one client for each request, so an old session is never kept.
- **Every token is refused at once** : the clock of the server is wrong. `date -u` must show the right time.

The REST API says the same thing in other words : `JWT expired`, code `PGRST303`, status `401`.

### PGRST125 : Invalid path specified in request URL { #pgrst125 }

Status `404`. The address has more after `/rest/v1/` than the name of a table.

- **`createClient` got the wrong URL.** Give it the address of the project alone, `https://<project>.supabase.co`. With `/rest/v1` at its end, every call goes to `/rest/v1/rest/v1/<table>`.
- A row by its id is a filter, not a path : `/rest/v1/tasks?id=eq.7`, never `/rest/v1/tasks/7`.
- A function is at `/rest/v1/rpc/<name>`. A table of another schema keeps its short name, and the schema goes in the header `Accept-Profile`, or `Content-Profile` for a write.

## Database REST : PGRST… { #rest }

| Code | Status | It says | What to do |
|---|---|---|---|
| `PGRST000` | 503 | The database does not answer | Is PostgreSQL running ? On API Maker, `npx api-maker doctor` says what is wrong |
| `PGRST002` | 503 | The schema could not be read | The database answers, but its schema can not be read : look at its log |
| `PGRST100` | 400 | `failed to parse filter (…)` | The query string is wrong : an unknown operator, a missing point. `details` shows the place |
| `PGRST101` | 405 | Cannot use this method on RPC | Functions take `GET` and `POST` only |
| `PGRST102` | 400 | The body is no JSON, or not the JSON this call takes | Send an object, or a list of objects with the same keys |
| `PGRST106` | 406 | `The schema must be one of the following: …` | Add the schema to `[api] schemas` |
| `PGRST107` | 406 | `None of these media types are available: …` | Ask for JSON or CSV in `Accept` |
| `PGRST116` | 406 | Cannot coerce the result to a single JSON object | [Above](#pgrst116) |
| `PGRST117` | 405 | Unsupported HTTP method | Use `GET`, `POST`, `PATCH`, `PUT` or `DELETE` |
| `PGRST119` | 400 | `A spread operation on '…' is not possible` | `...table(…)` works toward one row, not toward a list |
| `PGRST123` | 400 | Use of aggregate functions is not allowed | `sum()`, `avg()` and the others are off : [turn them on](rest.md#aggregates) |
| `PGRST124` | 400 | Query result exceeds max-affected preference constraint | Your `maxAffected()` stopped a write on too many rows : look at the filter |
| `PGRST125` | 404 | Invalid path specified in request URL | [Above](#pgrst125) |
| `PGRST127` | 400 | Feature not implemented | An aggregate inside `...table(…)` of a list. Leave the `...` out |
| `PGRST200` | 400 | `Could not find a relationship between 'a' and 'b'` | There is no foreign key between the two tables : add one, then `notify pgrst, 'reload schema';` |
| `PGRST201` | 300 | More than one relationship was found | Name the foreign key : `profiles!tasks_assignee_id_fkey(username)`. `hint` lists them |
| `PGRST202` | 404 | `Could not find the function …` | The name, or the names of the arguments, are not the ones of the function |
| `PGRST203` | 300 | Could not choose the best candidate function | Two functions have this name : give one another name, or other argument names |
| `PGRST204` | 400 | `Could not find the '…' column` | [Above](#pgrst204) |
| `PGRST205` | 404 | `Could not find the table '…'` | [Above](#pgrst205) |
| `PGRST301` | 401 | The JWT can not be used | It is no JWT of this project, or it was changed |
| `PGRST303` | 401 | The claims of the JWT can not be used : it expired more than 30 seconds ago, it is not valid yet, or its claims are no object | `supabase.auth.refreshSession()`, or sign in again |

## PostgreSQL : five characters { #postgresql }

| Code | Status | What happened | What to do |
|---|---|---|---|
| `23502` | 400 | A column which may not be null got no value | Send it, or give the column a default |
| `23503` | 409 | The row points at a row which is not there, or another row points at the one you delete | Write the parent first. Or `on delete cascade` |
| `23505` | 409 | This value is there already | [Above](#23505) |
| `23514` | 400 | A `check` of the table said no | `message` names the check |
| `22P02` | 400 | The text is no value of this type, such as `not-a-uuid` | Check the value before the call |
| `42501` | 401, 403 | A policy or a missing right refused | [Above](#42501) |
| `42703` | 400 | A column of the query is not there | Look at its name |
| `42883` | 404 | No such function, or no such operator for these types | Add a cast, or look at the arguments |
| `42P01` | 404 | No such table, inside a view or a function | A migration is missing : `supabase migration list` |
| `42P17` | 500 | `infinite recursion detected in policy` | A policy reads its own table. Put that query into a `security definer` function, and call it in the policy |
| `428C9` | 400 | A generated column can not be written | Leave it out of the row |
| `57014` | 500 | The statement took too long | Add an index, or ask for fewer rows |
| `P0001` | 400 | A function said `raise exception` | The message is yours |
| `PT402`, `PT…` | The number | A function said `raise … using errcode = 'PT402'` | The status is the number after `PT` |

## Auth { #auth }

| Code | Status | Why | What to do |
|---|---|---|---|
| `invalid_credentials` | 400 | Wrong mail or password | [Above](#invalid-credentials) |
| `email_not_confirmed` | 400 | The user did not open the confirmation mail | `supabase.auth.resend({ type: 'signup', email })` |
| `user_already_exists` | 422 | This address has an account | Sign in |
| `email_exists`, `phone_exists` | 422 | Another account has it | Use another one |
| `weak_password` | 422 | Shorter than `minimum_password_length`. On Supabase, also against `password_requirements` | Ask for a longer one |
| `same_password` | 422 | The new password is the old one | Ask for another one |
| `otp_expired` | 403 | The code or the link is too old, was used, or a newer one was sent | Ask for a new one. Some mail programs open links themselves : use the code |
| `over_email_send_rate_limit` | 429 | Too many mails to one address. On supabase.com also more than its 2 mails an hour without your own provider | Wait the seconds the message says. Set your own provider |
| `over_sms_send_rate_limit` | 429 | Too many SMS to one number | Wait the seconds the message says |
| `unexpected_failure`, `Error sending confirmation email` (or `recovery`, `magic link`…) | 500 | The mail could not go out : the provider refused it, or none is set | Look at the key of the provider, and at the sender address. On API Maker : [your own provider](mail.md#production), `npx api-maker hook list`, and the log |
| No code, the words of your function (`Resend did not take the message`) | 502 | The function of your Send Email or Send SMS hook could not send it | The log of the function says why. On API Maker, `npx api-maker doctor` names a missing key |
| `unexpected_failure`, `Unable to get SMS provider` | 500 | Nobody sends the SMS | Set [an SMS provider](mail.md#production) |
| `email_address_not_authorized` | 400 | supabase.com's own mail server writes to the members of your team only | Set your own provider there. API Maker has no such rule |
| `phone_provider_disabled` | 400 | Sign-in by phone is off | `[auth.sms] enabled = true`, and an SMS provider |
| `signup_disabled`, `email_provider_disabled`, `anonymous_provider_disabled` | 422 | This way of signing up is off | `[auth]` of `config.toml` |
| `otp_disabled` | 422 | `shouldCreateUser: false`, and there is no such user | Let them sign up first |
| `refresh_token_not_found`, `refresh_token_already_used` | 400 | The session ended, or two tabs or servers used one refresh token | Sign in again. On a server, keep the new token after each refresh |
| `session_not_found` | 403 | The user signed out, or was signed out | Sign in again |
| `bad_jwt` | 403 | The token is no token of this project, or it is too old | Look at the URL and the key of the client |
| `no_authorization` | 401 | The call needs the token of a user | Sign in first |
| `not_admin` | 403 | `auth.admin` with the publishable key | Use the secret key, on a server |
| `bad_oauth_state`, `bad_oauth_callback` | 400 | The browser came back without what it left with | The callback at the provider must be `<your API>/auth/v1/callback` |
| `bad_code_verifier`, `flow_state_not_found`, `flow_state_expired` | 403, 404, 400 | The code was asked for in one browser and used in another, or too late | Finish the sign-in in the same browser |
| `identity_already_exists` | 422 | This Google or GitHub account belongs to another user | Unlink it there first |
| `mfa_verification_failed` | 422 | Wrong code of the second factor | Look at the clock of the phone |
| `insufficient_aal` | 403 | The call needs the second factor | `mfa.challengeAndVerify()` first |
| `hook_timeout`, `hook_timeout_after_retry` | 422 | A hook of Auth did not answer in time, or not at all | Look at your function or at its address. `npx api-maker hook list` on API Maker |
| `hook_payload_invalid_content_type` | 400 | A hook answered something which is no JSON | Answer with `Content-Type: application/json` |
| `user_banned` | 400, 403 | An admin banned the user | `updateUserById(id, { ban_duration: 'none' })` |
| `user_not_found` | 404 | No user with this ID | |

## Storage { #storage }

Storage answers the status `400` for most errors, with the real one in `statusCode`.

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

```sql
-- A policy which lets each user write into a folder of their own
create policy "Own folder" on storage.objects for insert to authenticated
  with check (bucket_id = 'avatars' and (storage.foldername(name))[1] = (select auth.uid())::text);
```

## Edge Functions { #functions }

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

A webhook of Stripe or GitHub sends no JWT : set `verify_jwt = false` for its function, and check the signature in the code.

## Still stuck ? { #stuck }

- Ask PostgreSQL as the user : `set local role authenticated; set local request.jwt.claims = '{"sub": "<user id>", "role": "authenticated"}';` inside a transaction, then your query.
- On API Maker, `npx api-maker logs` shows the log of the engine, and the page **Policies** of the panel shows every policy as PostgreSQL has it.
- The calls themselves : [supabase-js cheat sheet](supabase-js-cheat-sheet.md).

## Run Supabase's APIs on your own server

API Maker is a free, open source backend which answers these APIs, errors included. [Run a Supabase app on API Maker](index.md).
