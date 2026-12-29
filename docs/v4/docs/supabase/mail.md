---
title: "Supabase Auth Emails and SMS on Your Own Server"
description: Send the emails and SMS of Supabase Auth with your own provider - Resend, SendGrid, SMTP, Twilio, Vonage. One command. On your computer, nothing to set up.
keywords: supabase smtp, supabase auth emails, supabase custom smtp, supabase send email hook, supabase send sms hook, supabase twilio, supabase resend, mailpit, confirmation email, magic link email, sms otp, api maker mail
---

# Mail and SMS

Auth sends mails (confirmations, magic links, codes, password resets, invites, changes of address) and SMS (sign-in codes). On your own server **your own provider** sends them, and one command sets it up. On your computer there is nothing to set up.

An app with real users needs its own provider on supabase.com too : the mail server built in there is for tests, with [2 mails an hour, to the members of your team only](https://supabase.com/docs/guides/auth/auth-smtp), and SMS always need a provider (read on 16 December 2026).

!!! abstract "In short"
    - **On your computer**, until you set a provider : every mail and every SMS stays there. Read them on the page **Mail and SMS** of the panel. Any email address and any phone number signs in.
    - **On the Internet** : `npx api-maker hook new send-email --provider=resend` writes a function which sends each mail with your provider. `hook new send-sms` does the same for SMS.
    - These are Supabase's own Send Email and Send SMS hooks. A hook your project has already works as it is.

## On your computer { #local }

The engine keeps each mail and each SMS in its mail catcher. You need no account at any provider, and nothing leaves your machine as long as no hook sends the messages out.

- Read them on the page **Mail and SMS** of the panel's [Supabase section](panel.md).
- The catcher answers Mailpit's API on the mail port (`54324`) : `GET /api/v1/messages`, `GET /api/v1/message/{id}`, `GET /api/v1/search`, `DELETE /api/v1/messages`. Tests which read the mails of Supabase's Mailpit read them here unchanged.
- An SMS is there too, with the tag `sms`. With `[auth.sms] enabled = true`, any phone number signs in on your computer : no provider, no list of test numbers.
- It keeps the newest 1,000 messages in memory : a restart empties it.

The texts are your own templates, else Supabase's : `[auth.email.template.<kind>]` and `[auth.sms] template` of the [settings of `supabase/`](project-mode.md#supabase-settings).

`[auth.email.notification.<name>] enabled = true` sends a mail when something changed : `password_changed`, `email_changed`, `phone_changed`, `identity_linked`, `identity_unlinked`, `mfa_factor_enrolled`, `mfa_factor_unenrolled`. With a `subject` and a `content_path` of your own, as on Supabase.

Your computer is what `[api] external_url` says : an address of this machine or of a private network. A project with a public address sends its messages out, as below.

## On the Internet : your own provider { #production }

### 1. Write the function

```sh
npx api-maker hook new send-email --provider=resend
npx api-maker hook new send-sms --provider=twilio    # phone sign-in
```

The command writes an Edge Function into your project, turns its hook on in `api_maker/config.toml`, and makes the secret which signs each call. The function is yours : read it, change it, commit it.

| For | `--provider=` | The secrets it needs |
|---|---|---|
| Mail | `resend` | `RESEND_API_KEY`, `MAIL_FROM` |
| Mail | `sendgrid` | `SENDGRID_API_KEY`, `MAIL_FROM` |
| Mail | `postmark` | `POSTMARK_SERVER_TOKEN`, `MAIL_FROM` |
| Mail | `smtp` : any mail server | `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM` |
| Mail | `http` : an API of your own | `MAIL_API_URL`, `MAIL_API_KEY`, `MAIL_FROM` |
| SMS | `twilio` | `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM` |
| SMS | `messagebird` | `MESSAGEBIRD_ACCESS_KEY`, `MESSAGEBIRD_ORIGINATOR` |
| SMS | `vonage` | `VONAGE_API_KEY`, `VONAGE_API_SECRET`, `VONAGE_FROM` |
| SMS | `textlocal` | `TEXTLOCAL_API_KEY`, `TEXTLOCAL_SENDER` |
| SMS | `http` : an API of your own | `SMS_API_URL`, `SMS_API_KEY` |

Without `--provider`, it takes the one your Supabase settings name (`[auth.sms.twilio]`, `[auth.email.smtp]`), and the values it finds there.

### 2. Give it the keys of your provider

```sh
npx api-maker supabase secrets set RESEND_API_KEY=… MAIL_FROM="My App <hello@example.com>"
```

### 3. Try it

Start the engine again. On the page **Mail and SMS**, send yourself a test : it goes the same way as the mails of Auth. Then look at the whole setup :

```sh
npx api-maker hook list     # the hooks which are on, and what is wrong with one
npx api-maker doctor        # how the mails and the SMS go out, and which key is missing
```

A message which can not go out fails its request, as on Supabase. The answer is what your function said : `502`, such as `Resend did not take the message`. Without a provider it is `500`, `Error sending confirmation email`. The reason is in the log of the engine and in the log of the function.

### 4. On your server

The function and its settings came with your code. The secret did not : each machine has its own, in `api_maker/.env.secrets`. Run the same command there once, and give it the keys :

```sh
npx api-maker hook new send-email
npx api-maker supabase secrets set RESEND_API_KEY=… MAIL_FROM="My App <hello@example.com>"
```

!!! warning "Without a provider, a server on the Internet sends nothing"
    Sign-up and password reset then answer an error. `doctor` and the panel say so. For a first test on a server, `[mail] sending = "catcher"` keeps the mails in the panel instead.

## The function { #function }

This is the whole function for Resend. The other ones look the same.

```ts
// api_maker/edge_functions/send-email/index.ts
import { type EmailEvent, hook, type Mail, needed, taken } from '../_shared/auth-hook.ts'

hook<EmailEvent>('SEND_EMAIL_HOOK_SECRET', async ({ email_data }) => {
    // The mails are ready : the templates of the project, with their code and their link.
    for (const mail of email_data.mails ?? []) await send(mail)
})

async function send({ to, subject, html }: Mail) {
    const answer = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: { 'content-type': 'application/json', authorization: `Bearer ${needed('RESEND_API_KEY')}` },
        body: JSON.stringify({ from: needed('MAIL_FROM'), to: [to], subject, html }),
    })
    await taken('Resend', answer)
}
```

`_shared/auth-hook.ts` checks the signature of each call, so nobody else can use your function to send mails.

## A hook of your own { #hooks }

The settings are Supabase's. Keep them in `supabase/`, or write them in `api_maker/config.toml` :

```toml
[auth.hook.send_email]
enabled = true
uri = "https://example.com/hooks/send-email"
secrets = "env(SEND_EMAIL_HOOK_SECRET)"      # v1,whsec_…

[auth.hook.send_sms]
enabled = true
uri = "pg-functions://postgres/public/send_sms"
```

The engine sends what Supabase sends, signed the same way ([Standard Webhooks](https://www.standardwebhooks.com)), and adds two things :

| In the payload | What it is |
|---|---|
| `email_data.mails` | The finished mails : `to`, `subject`, `html`, made from your templates. A change of address may have two |
| `sms.text` | The finished text of the SMS |

[The hooks of Auth](auth.md#hooks) : every hook, its time limit and its answers.

## From your own code { #code }

Your code may send a mail itself. `auth.admin.generateLink()` gives the link, the code and the hash, and sends nothing :

```ts
const { data } = await admin.auth.admin.generateLink({
  type: 'recovery',
  email,
  options: { redirectTo: 'https://app.example.com/new-password' },
})
// data.properties : action_link, email_otp, hashed_token
```

| `type` | In place of | What it needs |
|---|---|---|
| `signup` | `auth.signUp()` | `email`, `password` |
| `magiclink` | `auth.signInWithOtp()` | `email` |
| `recovery` | `auth.resetPasswordForEmail()` | `email` |
| `invite` | `auth.admin.inviteUserByEmail()` | `email` |

Count the calls of such code : a page anyone reaches should not send mails without a limit.

**No confirmation mail at all ?** With `[auth.email] enable_confirmations = false`, people use the app as soon as they sign up.

## The settings { #settings }

| Key of `api_maker/config.toml` | What it does |
|---|---|
| `[mail] sending` | `"catcher"` : every mail stays in the catcher. `"hook"` : your function sends them. Not set : the hook when it is on, else the catcher on your computer |
| `[mail] keep_copy` | A copy of each mail in the catcher too. Default : yes on your computer, no on a server |
| `[mail] port`, `bind` | Where the catcher listens. Default : the port of the Supabase project, else `54324`, on `127.0.0.1` only |
| `[sms] sending` | `"catcher"` or `"hook"`, as for the mails |

With a hook on, and its secret on your computer, the messages go out from there too. To try the app without sending anything : `sending = "catcher"`.

## By SMTP, with API Maker Enterprise { #smtp }

!!! info "Part of API Maker Enterprise"
    [API Maker Enterprise](/v4/docs/enterprise/index.html) has an SMTP client of its own : it sends the mails with no function. Without Enterprise, `--provider=smtp` above uses the same mail server.

```toml
[mail]
sending = "smtp"          # catcher | hook | smtp | account
keep_copy = true          # a copy of each mail in the catcher too

[auth.email.smtp]         # Supabase's own keys
host = "smtp.example.com"
port = 587
user = "apikey"
pass = "env(SMTP_PASS)"
admin_email = "no-reply@example.com"
sender_name = "My app"
security = "STARTTLS"     # STARTTLS or TLS ; from the port when missing
```

| `sending` | Where a mail goes |
|---|---|
| `smtp` | The SMTP server of `[auth.email.smtp]` |
| `account` | The [Outgoing Email](/v4/docs/features/outgoing-email.html) server of the project's account |

The password is never in `config.toml` : its value goes into `api_maker/.env.secrets`. The page **Mail and SMS** of the panel sets all of this too.

## Related

- [Auth](auth.md) : every way to sign in, and every hook.
- [Edge Functions](functions.md#secrets) : where the keys of your provider are kept.
