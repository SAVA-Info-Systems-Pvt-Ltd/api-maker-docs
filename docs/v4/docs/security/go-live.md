---
title: Before You Go Live
description: The checklist before an API Maker server takes real users - default passwords, the default API user and group, the row gate, public APIs, HTTPS and backups.
keywords: go live checklist, production checklist, default password, default group, row level security, HTTPS, backups, API Maker security
---

# Before you go live

A new installation is set up for its first steps, not for real users. Go through this list before real data arrives, and again after a big change.

!!! abstract "In short"
    - Change the default passwords, and replace the API user `default` and the group `Default`.
    - Say whose the rows are on every table people reach, and run the security report.
    - HTTPS only, private databases, backups you have restored once.

## Accounts and passwords

- [ ] **Change the passwords of the admin panel.** A new installation has two users, `root@root.com` (`R00t_123456789`) and `admin@admin.com` (`Admin_123456789`). Signed in as `root@root.com`, change the first on the page **Admin Users**, in the row of the root user. Signed in as `admin@admin.com`, click your name at the top right : **User Info**, **Change password**.
- [ ] **Turn on [two-factor sign-in](/v4/docs/features/security-features.html#two-factor-sign-in)** for the people of the admin panel.
- [ ] **Replace the API user `default`.** Its password is in the secret (`common.apiUserPasswords.default`) : empty on a new account, or the one your installation gives every new account. Give each application an [API user](/v4/docs/apis-security/api-user-permission.html) of its own with a long password, and delete `default` or change its password.

## Who reaches what

- [ ] **Replace the group `Default`.** It grants everything. Make small [groups](/v4/docs/apis-security/api-group-permission.html), one per screen or per job, with the tables, APIs and fields each needs, and no `allCollections` or `allSystemApis`.
- [ ] **Close the row gate.** Every table people reach through the generated APIs needs its owner : [in the settings of the table](/v4/docs/settings/collectionSettings.html#row-access), or in a [row scoping pre hook](/v4/docs/apis-all/hooks/preHook-api.html#narrow-a-request-to-the-rows-of-the-caller). The owner is then in every filter, and on every write.
- [ ] **Run the [security report](/v4/docs/apis-security/api-security-report.html)** and fix or skip, with a reason, every finding. Aim for grade A. In a pipeline : [`npm run security`](/v4/docs/apis-security/api-security-report.html#from-the-terminal).
- [ ] **Review what is public.** The APIs marked `IS_PUBLIC`, and the [system APIs](/v4/docs/settings/systemApiSettings.html) opened over HTTP : each one has a reason.
- [ ] **List the [allowed origins](/v4/docs/features/security-features.html#allowed-origins)** of your web apps, so browsers on other sites are refused.

## The server

- [ ] **HTTPS only.** Give the reverse proxy of the server your domains (see [HTTPS and addresses](/v4/docs/getting-started/install-on-server.html#https-and-addresses)), so tokens never travel in clear. The [built-in web server](/v4/docs/features/built-in-web-server.html) of API Maker Enterprise does it too.
- [ ] **A Supabase app ? Give it keys of its own.** A project of the Supabase CLI starts with keys everyone knows : [your own keys](/v4/docs/supabase/production.html#keys). And set [a limit for sign-in](/v4/docs/supabase/production.html#limit) in the web server in front.
- [ ] **Keep the databases private.** Your databases, and the MongoDB and Redis of API Maker, answer on a private network or on the server itself, never on the internet.
- [ ] **Back up.** The data of API Maker (`api_maker_be store backup` for SQLite, `mongodump` for MongoDB), your own databases, and `/root/config/.env` : a backup you have restored once is the one you can trust.

## Your code

- [ ] **Run only code you trust on the server.** The sandboxes stop faulty code, not hostile code : read [what they protect](/v4/docs/security/overview.html#sandboxes). For clients who must not see each other's data, use separate servers.
- [ ] **Keep secrets in the secret.** No key or password written in the code : the [code scan](/v4/docs/apis-security/api-security-report-reference.html#the-code-scan) of the report finds them.
- [ ] **Run the [test cases](/v4/docs/test-cases/test-cases.html)** : `npm run test` in the folder of the local client.

## Related

- [Security overview](/v4/docs/security/overview.html) · [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html) · [Secrets](/v4/docs/secrets/secrets.html)
