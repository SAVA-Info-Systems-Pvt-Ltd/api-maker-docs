---
title: Supabase Auth on Your Own Server (GoTrue API)
description: "/auth/v1 of API Maker answers Supabase Auth's API on its own tables: passwords, magic links, OAuth, ID tokens, SAML, passkeys, MFA and the admin APIs."
keywords: supabase access token, supabase jwt verify, supabase jwks, supabase get access token, supabase refresh token, supabase auth self hosted, supabase auth alternative, gotrue, auth v1, sign in, magic link, otp, sms, mfa, totp, oauth, id token, saml, sso, passkeys, webauthn, auth hooks, custom access token hook, api maker
---

# Auth

`/auth/v1` answers the API of Supabase Auth (GoTrue), on Supabase's own tables in the `auth` schema. supabase-js's `auth` works unchanged, and users who signed up on Supabase sign in with their old passwords.

!!! abstract "In short"
    - Sign-up and sign-in by password, magic link and email code, anonymous users, refresh tokens, sign-out.
    - OAuth providers (PKCE and implicit flows), sign-in with an ID token, SAML single sign-on, passkeys.
    - MFA with TOTP, WebAuthn, a phone and recovery codes, the admin APIs, and [every hook of Supabase Auth](#hooks).
    - [CAPTCHA, limits, rules for passwords, an end for sessions](#guards), from the settings you have.
    - Mails and SMS : nothing to set up on your computer, your own provider on the Internet. [Mail and SMS](mail.md) says how.

## One person signs up, step by step { #steps }

**1. The call of your app** is the one you have :

```ts
await supabase.auth.signUp({ email, password, options: { data: { name: 'Omar Haddad' } } })
```

With `[auth.email] enable_confirmations = true`, the account waits. An early sign-in answers `400 email_not_confirmed`.

**2. The mail waits in the panel** while you build, on the page **Supabase → Mail and SMS**. No mail leaves your computer :

--8<-- "docs/v4/common/screens/sb-mail.html"

**3. The link is opened, and the person is a user.** Users are rows of `auth.users` in your PostgreSQL, their passwords are bcrypt hashes, as Supabase keeps them. That is why nobody needs a new password after a move. The page **Supabase → Auth** lists them :

--8<-- "docs/v4/common/screens/sb-auth.html"

**4. The app has a session now** : an [access token](#access-token), which says who asks, and a refresh token, which brings the next one.

**5. On the Internet, your own provider sends the mails.** One command writes the function : `npx api-maker hook new send-email --provider=resend`. The page **Supabase → Mail and SMS** keeps the command ready to copy, and sends you a test. [Mail and SMS](mail.md#production) has the rest.

--8<-- "docs/v4/common/screens/sb-mail-ways.html"

## What is answered

| Part | Done |
|---|---|
| `signup`, `token` (`password`, `refresh_token`, `pkce`), `logout` (`global`, `local`, `others`) | Yes |
| `otp`, `verify` (email, token hash, links), `resend`, `recover`, `reauthenticate` | Yes |
| Phone numbers : `otp` and `verify` of type `sms` and `phone_change`, `resend` | Yes, [with your own SMS provider](mail.md#production). On your computer, with any number |
| `user` : read, update (email, phone, password, metadata) | Yes |
| Anonymous sign-ins | Yes |
| `factors` : TOTP, WebAuthn and phone enroll, challenge, verify, unenroll ; `aal2` and `amr` in the token | Yes |
| `factors/recovery-codes` : ten codes to come back with when the phone is lost (`auth.mfa.recoveryCodes`) | Yes |
| `authorize`, `callback` : OAuth providers, PKCE and implicit flows, account linking | Yes |
| `token?grant_type=id_token` : sign-in with an ID token of Apple, Google, Azure, Facebook, Keycloak, Kakao | Yes |
| `admin/custom-providers` : any server which speaks OAuth 2.0 or OpenID Connect as a provider (`custom:<name>`) | Yes |
| `user/identities/authorize`, `DELETE user/identities/{id}` : linking by hand (`enable_manual_linking`) | Yes |
| `sso`, `sso/saml/acs`, `sso/saml/metadata`, `admin/sso/providers` : SAML single sign-on | Yes |
| `passkeys` : register, sign in, list, rename, remove ; `admin/users/{id}/passkeys` | Yes |
| `admin/users` (list, create, read, update, delete, ban), `admin/generate_link`, `invite` | Yes |
| `settings`, `health`, `.well-known/jwks.json` | Yes |
| `oauth/clients/register`, `oauth/authorize`, `oauth/token`, `oauth/userinfo`, `admin/oauth/clients` : [your project as an OAuth 2.1 server](#oauth-server) | Yes |
| [The hooks](#hooks) : `pg-functions://` and `https://` | Yes, all seven |
| Your email templates, from the settings of `supabase/`, with `{{ if }}` and the rest of Go's templates | Yes |
| Mails which tell somebody that their password, address, phone or factors changed (`[auth.email.notification.<name>]`) | Yes |

## The access token { #access-token }

The access token is a JWT which says who the caller is. supabase-js puts it into every call by itself. You need it by hand for a program without supabase-js, or for a server of your own.

**Get it** in the app of the signed-in user :

```ts
const { data: { session } } = await supabase.auth.getSession()
session?.access_token      // eyJhbGciOiJFUzI1NiIs…
```

**Send it** together with the publishable key :

```sh
curl "$SUPABASE_URL/rest/v1/tasks?select=id,title" \
  -H "apikey: $SUPABASE_PUBLISHABLE_KEY" \
  -H "Authorization: Bearer $ACCESS_TOKEN"
```

**What is in it.** Your policies read it with `auth.uid()` and `auth.jwt()` :

```json
{
  "iss": "https://api.example.com/auth/v1",
  "sub": "fca32839-995a-44fc-8ca5-a13078507c57",
  "aud": "authenticated",
  "role": "authenticated",
  "email": "priya@studio-north.example",
  "aal": "aal1",
  "exp": 1798491402
}
```

**Check it on a server of your own.** The public key is at an address, so your server needs no secret :

```ts
import { createRemoteJWKSet, jwtVerify } from 'jose'

const keys = createRemoteJWKSet(new URL('https://api.example.com/auth/v1/.well-known/jwks.json'))

const { payload } = await jwtVerify(token, keys, { issuer: 'https://api.example.com/auth/v1', audience: 'authenticated' })
payload.sub      // the id of the user
```

A changed token throws `signature verification failed`, one which is too old `"exp" claim timestamp check failed`.

### Which token is which ? { #which-token }

| Name | What it is | How long it holds | Where it may be |
|---|---|---|---|
| Access token | Says which user asks | One hour, or `[auth] jwt_expiry` seconds. supabase-js brings the next one in time | The browser of that user |
| Refresh token | Brings a new access token | Good once : each refresh gives a new one | The browser of that user |
| Publishable key, `sb_publishable_…` | Names your project. Your policies decide what it may do | Until you change it | Everywhere |
| Secret key, `sb_secret_…` | Passes every policy | Until you change it | Your servers only |
| `SUPABASE_ACCESS_TOKEN`, `sbp_…` | Your own account at supabase.com, for its command line and its Management API | As you set it there | Your computer, your CI |

API Maker has no token like the last one : `npx api-maker` works on the project of the folder you are in, without an account and without a sign-in.

### Tokens in detail { #tokens }

Access tokens are ES256, signed with the key of the project ; `/.well-known/jwks.json` gives its public key. Refresh tokens rotate, with Supabase's reuse interval. The errors are GoTrue's, with their codes (`weak_password`, `otp_expired`, `mfa_verification_failed`…) and the `x-sb-error-code` header.

## OAuth

`signInWithOAuth` goes to `authorize`, which sends the browser to the provider of `[auth.external.<provider>]` (`client_id`, `secret = "env(…)"`, `redirect_uri`, `url` for GitHub Enterprise, GitLab, Keycloak, WorkOS). The provider comes back to `callback`, which signs the user in, or makes them, links the identity to the account of the same verified email (as GoTrue decides it), and sends the browser to `redirect_to` : a code for the PKCE flow, tokens in the fragment for the implicit one. The state is signed with the project's JWT secret and lasts five minutes.

The presets of Supabase's providers : Apple, Azure, Bitbucket, Discord, Facebook, Figma, Fly, GitHub, GitLab, Google, Kakao, Keycloak, LinkedIn, Notion, Slack, Snapchat, Spotify, Twitch, Twitter, Vercel, WorkOS, X, Zoom. Any other server which speaks OAuth 2.0 or OpenID Connect is a provider of your own, made with `supabase.auth.admin.customProviders`.

## ID tokens

`signInWithIdToken` sends the token of a native sign-in (Apple, Google…) : its signature is checked with the provider's keys (its JWKS), then its issuer, audience (`client_id`), time and nonce (`sha256`), as GoTrue checks them.

## SAML single sign-on

Single sign-on lets the staff of a company sign in with their company account (Okta, Microsoft Entra ID, Google Workspace…), without a password of your app. It is free here, as the rest.

With `[auth.saml] enabled = true`, an admin adds an identity provider by its metadata (`admin/sso/providers`, an XML or an `https://` URL) and its domains. `signInWithSSO` sends the browser to the provider ; its answer comes back to `sso/saml/acs`. The signature is checked with the certificates of the metadata only, with SHA-256 or stronger (SHA-1 is refused). With `allow_encrypted_assertions = true` the assertions may be encrypted. `[auth.saml] private_key` signs the requests the engine sends. `sso/saml/metadata` gives the metadata of the project.

The admin adds the company's identity provider once, with the secret key :

```bash
curl -X POST "$API_URL/auth/v1/admin/sso/providers" \
  -H "apikey: $SECRET_KEY" -H "Authorization: Bearer $SECRET_KEY" -H "Content-Type: application/json" \
  -d '{"type": "saml", "metadata_url": "https://idp.example.com/metadata", "domains": ["example.com"]}'
```

Then a person of `example.com` signs in : the browser goes to the company's sign-in page, and comes back signed in.

```ts
const { data, error } = await supabase.auth.signInWithSSO({ domain: 'example.com' })
if (data?.url) window.location.href = data.url
```

The panel's **Supabase → Auth** page shows whether SAML is on, and each identity provider with its domains.

## Passkeys

With `[auth.passkey] enabled = true` and `[auth.webauthn] rp_id`, `rp_display_name`, `rp_origins`, a user registers a passkey and signs in with it (the `amr` says `passkey`). `[auth.mfa.web_authn] enroll_enabled` and `verify_enabled` make WebAuthn a second factor, as TOTP.

## Codes for a lost phone { #recovery-codes }

With `[auth.mfa.recovery_codes] enroll_enabled = true` and `verify_enabled = true`, a user who has a second factor gets ten codes, shown once. Each one signs in once, in the place of the lost phone :

```ts
const supabase = createClient(url, key, { auth: { experimental: { recoveryCodes: true } } })

const { data } = await supabase.auth.mfa.recoveryCodes.generate()   // show data.codes, once
await supabase.auth.mfa.recoveryCodes.verify({ code: 'k4m9-x7qp-2ab7-ht3z' })
```

The user has a verified factor already, and is signed in with it : codes are never the only factor.

After five wrong codes nobody tries for a quarter of an hour.

## Phone codes { #phone }

With `[auth.sms] enabled = true`, people sign in with a code they get by SMS.

- **On your computer** any number works : the code is on the page **Mail and SMS** of the panel.
- **On the Internet** your own provider sends it : `npx api-maker hook new send-sms --provider=twilio` ([every provider](mail.md#production)).
- A number of `[auth.sms.test_otp]` signs in with its fixed code everywhere, and no SMS is sent. Good for the reviewers of app stores.

```toml
[auth.sms]
enabled = true

[auth.sms.test_otp]
15550001111 = "123456"
```

## Mails

[Mail and SMS](mail.md) says where the mails go : to the panel on your computer, to your own provider on the Internet.

A link of a mail, and an OAuth sign-in, go only to the addresses of `[auth] site_url` and `additional_redirect_urls`, as on Supabase.

## Accounts nobody confirmed { #confirm }

With `[auth.email] enable_confirmations = true`, a new account waits until its owner opens the link of the mail or types its code. As on Supabase :

- Until then its password does not sign in (`email_not_confirmed`, `phone_not_confirmed`), whatever the setting says by now. An admin confirms an account with `supabase.auth.admin.updateUserById(id, { email_confirm: true })`.
- When the owner comes in by a magic link or a forgotten password instead, a password set before is gone : somebody else may have written it.
- `enable_signup = false` takes nobody new, by a magic link or a code neither.

## Hooks { #hooks }

A hook is your own code at a step of Auth : a function of the database, or a URL such as an Edge Function. The settings, the payloads and the signatures are Supabase's, so a hook written for Supabase works here.

| `[auth.hook.<name>]` | When | What it can do |
|---|---|---|
| `send_email` | A mail goes out | Send it with [your own provider](mail.md#production) |
| `send_sms` | An SMS goes out | Send it with [your own provider](mail.md#production) |
| `custom_access_token` | A token is made | Change its claims, such as a role for your policies |
| `before_user_created` | Somebody is about to become a user | Refuse them |
| `after_user_created` | Somebody became a user | Tell another system |
| `password_verification_attempt` | Somebody tried a password | Refuse the try, and sign the user out |
| `mfa_verification_attempt` | Somebody tried a second factor | Refuse the try, and sign the user out |

```toml
[auth.hook.custom_access_token]
enabled = true
uri = "pg-functions://postgres/public/custom_access_token_hook"

[auth.hook.before_user_created]
enabled = true
uri = "https://api.example.com/functions/v1/who-may-join"
secrets = "env(WHO_MAY_JOIN_SECRET)"        # v1,whsec_…
```

- A function of the database has 2 seconds, a URL has 5 seconds.
- A call over HTTP is signed as [Standard Webhooks](https://www.standardwebhooks.com) says. Make a secret with `echo "v1,whsec_$(openssl rand -base64 32)"`. Two secrets between `|` let you change one without a break.
- A refusal is `{ "error": { "http_code": 403, "message": "Only with an invite" } }` : the app gets that status and that message.
- A hook which is on and can not be called refuses its step, and the log says why. `npx api-maker hook list` shows each one.
- An Edge Function of the project is called inside the engine, with no request over the network. Set `verify_jwt = false` for it : the signature says who calls.

On supabase.com, the two `…_verification_attempt` hooks need the Team or the Enterprise plan ([its docs](https://supabase.com/docs/guides/auth/auth-hooks), read on 16 December 2026). Here they are free, as the rest.

## Who may try, and how often { #guards }

These settings of `supabase/` are followed as Supabase follows them, since 4.8.2 :

| Setting | What it does |
|---|---|
| `[auth.captcha]` (`enabled`, `provider`, `secret`) | Who signs up, signs in with a password or asks for a mail brings the proof of hCaptcha or Cloudflare Turnstile : `options: { captchaToken }`. Without it the answer is `400 captcha_failed`. Your server, with the secret key, needs none. While `secret` has no value on a machine, nobody is asked there, and `npx api-maker doctor` says so |
| `[auth.rate_limit]` | How often one address may sign up, sign in, ask for codes and renew its token. Past that the answer is `429 over_request_rate_limit` |
| `minimum_password_length`, `password_requirements` | What a new password must have. `422 weak_password` says what is missing |
| `secure_password_change`, `require_current_password` | A signed-in user who changes the password signed in within a day, or proves it with a code ; or says the password they have |
| `[auth.sessions]` `timebox`, `inactivity_timeout` | When a session ends : so long after its sign-in, or after its last use |
| `[auth.mfa] max_enrolled_factors` | How many second factors one user may have |

The limits of `[auth.rate_limit]` count once people reach the project from the Internet : on your own machine, and between your servers, nothing is counted. The import writes `[auth.rate_limit] enabled = true` into `api_maker/config.toml`. A project which moved before has no such line : add it to turn the limits on.

What happened is kept in `auth.audit_log_entries`, as on Supabase : who signed in, who changed a password, what your server did to an account. `[auth.audit_log] disable_postgres = true` keeps nothing.

## What is not there { #not-there }

| Part of Supabase Auth | In its place |
|---|---|
| Codes by WhatsApp (`channel: 'whatsapp'`) | Codes by SMS |
| Sign-in with a Web3 wallet (`signInWithWeb3`) | None |
| `email_sent` and `sms_sent` of `[auth.rate_limit]` : how many go out in an hour | Your provider counts them. `max_frequency` of the mails and SMS is applied |
| The SMS providers of the settings (`[auth.sms.twilio]`…) | One command writes a function with your values : `npx api-maker hook new send-sms --provider=twilio` ([Mail and SMS](mail.md#production)) |

## Your project as an OAuth server { #oauth-server }

Other programs can sign the users of your project in, with OAuth 2.1 : an AI assistant which calls your MCP server, or an app of a partner. Turn it on in the settings of `supabase/`, as on Supabase :

```toml
[auth.oauth_server]
enabled = true
authorization_url_path = "/oauth/consent"   # the page of your app which asks the user
allow_dynamic_registration = true           # a program registers itself, as MCP clients do
```

1. The program reads `/auth/v1/.well-known/oauth-authorization-server`, and registers itself at `oauth/clients/register`. Without `allow_dynamic_registration`, you register it with `supabase.auth.admin.oauth`.
2. It sends the browser to `oauth/authorize`, with PKCE. API Maker opens the page of your app.
3. Your page shows who asks, and answers with `supabase.auth.oauth.approveAuthorization()` or `denyAuthorization()`.
4. The program takes its tokens at `oauth/token`. They hold `client_id` and `scope`, so a policy of the database can tell them apart.

Such a token reads and writes the data of that user, through your policies. It can not change the user's account. The user sees the programs they said yes to with `supabase.auth.oauth.listGrants()`, and takes one back with `revokeGrant()`.

## Tokens of another sign-in service { #third-party }

Your app may sign people in with Firebase Auth, Auth0, Amazon Cognito, Clerk or WorkOS, and send their tokens to API Maker, as Supabase's third-party auth allows. Name the service in the settings of `supabase/`, as for Supabase :

```toml
[auth.third_party.firebase]
enabled = true
project_id = "my-firebase-project"
```

| Service | Its settings | The issuer of its tokens |
|---|---|---|
| `firebase` | `project_id` | `https://securetoken.google.com/<project_id>` |
| `auth0` | `tenant`, and `tenant_region` when it has one | `https://<tenant>.<tenant_region>.auth0.com` |
| `aws_cognito` | `user_pool_id`, `user_pool_region` | `https://cognito-idp.<user_pool_region>.amazonaws.com/<user_pool_id>` |
| `clerk` | `domain` : `clerk.example.com` or `example.clerk.accounts.dev` | `https://<domain>` |
| `workos` | `issuer_url` | `issuer_url` |
| `custom.<name>` : an issuer of OpenID Connect of your own | `issuer_url` : `http` or `https`, no query | `issuer_url` |

- One service at a time, and as many issuers of your own as you need. A wrong setting stops the engine at its start, with the Supabase CLI's words.
- A token is taken when its `iss` is one of these issuers, a key that issuer publishes signed it, and it has not expired.
- Its `role` claim is the role it runs as, `anon` when it has none. Give your users `role: "authenticated"` in the service, as Supabase's docs say.
- Policies read its claims with `auth.jwt()`, and its user with `auth.jwt() ->> 'sub'`.
- Such a token works with `/rest/v1`, `/graphql/v1`, `/storage/v1`, `/realtime/v1`, the Edge Functions and the APIs of API Maker. `/auth/v1` takes the project's own tokens only, as Supabase's Auth does.
- The engine reads the keys of each issuer when it starts (at its `/.well-known/openid-configuration`), then every hour, and once more for a key it does not know yet. An issuer it can not reach is named in its log.

## Related

- [Supabase error codes](error-codes.md#auth) : `invalid_credentials`, `otp_expired`, `email_not_confirmed`… and their fix.
- [supabase-js cheat sheet](supabase-js-cheat-sheet.md#auth) : every sign-in, ready to copy.
- [Row Level Security](policies.md) : what a signed-in user may read.
