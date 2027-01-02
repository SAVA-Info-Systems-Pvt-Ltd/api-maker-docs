---
title: Bring the Data of a Supabase Project, and Switch
description: "Connect a project at supabase.com: rows, users with passwords, files, cron jobs, queues and Vault come over. Sync until both are equal, then switch."
keywords: supabase data migration, migrate supabase database, supabase users passwords migration, sync supabase to postgres, supabase live migration, move supabase storage files, supabase zero downtime migration, api maker cloud
---

# Bring the data, and switch

In [API Maker Cloud](cloud.md) the data of a project at supabase.com comes with a connection string. You can sync as often as you like, compare both sides, and switch on a day you choose. **Nothing is changed in your project at Supabase**, and your app goes on there until you switch.

!!! abstract "In short"
    - Two things connect it : the connection string of the database, and a secret key for its files.
    - Everything comes : tables, rows, people with their passwords, files, cron jobs, queues, secrets of Vault, roles, policies.
    - The next sync brings only what changed. By hand, every hour, every night, or [live](#live).
    - Until the switch this side sends no mail, runs no job and calls no webhook.
    - The switch is a last sync and a comparison. With a live copy your app stands still for seconds.

## Connect { #connect }

Open the project, then **Data**.

1. At supabase.com press **Connect**, choose **Session pooler**, and copy the string. It begins with `postgresql://`.
2. Enter the password of the database in its own field.
3. Enter a secret key (`sb_secret_…`), from **Project Settings**, **API Keys**. It reads the files of Storage. Without it everything else comes.

The string is sealed in our vault, and works on the server of your project only. **Disconnect** deletes it there and here.

??? question "It does not connect"
    - **Direct connection** of Supabase is reached over IPv6 only. We say so, and offer the address of the pooler instead.
    - **Network restrictions** : add the address of your server, which the page names, at Supabase under **Database**, **Network Restrictions**.
    - **Wrong password** : it is the one of the database, not the one of your account. You can make a new one under **Database Settings**. Your app at Supabase does not use it, unless you gave it the connection string yourself.

## What comes { #what }

| | |
|---|---|
| **Structure** | Your migrations make it. What somebody made by hand at Supabase, and is in no migration, is listed : you choose what comes |
| **Rows** | Each table in one piece, as it was at one moment. Sequences go on where they were |
| **People** | With their passwords, providers, passkeys and sessions. Nobody has to sign up again |
| **Files** | Every bucket, with the owner and the type of each file |
| **Cron jobs, queues, database webhooks** | They rest here until the switch |
| **Vault** | The secrets, sealed with a new key |
| **Edge Functions of the dashboard** | With an access token (`sbp_…`), which is used once. You get the files for your repository too |

!!! info "Settings of sign-in"
    Whether an email address has to be confirmed, whether everybody can sign up, and which providers are on lies in no table. With the secret key both sides are compared, and each setting which differs is shown : take the one of Supabase with a click, or leave it as it is here.

What does not come, because nobody can read it there : the values of Edge Function secrets, and the client secrets of sign-in providers. Enter them under **Secrets**.

## Sync { #sync }

**Sync now** brings what changed since the last time. Tables with a column like `updated_at`, or which only grow, are read from there on. Other tables are compared by sums of blocks, so little is read over the network.

Did somebody change a row on both sides ? You choose who wins : the row of Supabase, which is usual before the switch, or the row here.

!!! tip "Old addresses in your data"
    Rows, functions and cron jobs may name `https://<ref>.supabase.co`, for example a column with the address of a picture. The page lists the places. One click changes them, now and with every later sync.

### A live copy { #live }

**Follow every change** in the menu uses PostgreSQL's logical replication. Your database here then is some seconds behind, all the time, so the last sync is short. It makes a publication and a slot at Supabase, and takes them away again with the switch.

## Are both sides equal ? { #proof }

After every sync they are compared : the number and the sum of the rows of each table, people by how they sign in, files, rights, policies, extensions, cron jobs and queues. **Both sides beside each other** shows every line. What changes at Supabase while it is counted is named apart.

## The switch { #switch }

1. Try your app at its new address, as long as you want. Change the addresses in [the guide](cloud.md#addresses) which can be there beside the old ones, such as callbacks of sign-in providers.
2. **Stop writing at Supabase** : take the app offline there, or show a page which says so. The dialog has the SQL which closes the database there for writing, and the one which opens it again.
3. Press **Switch over**. The last changes come, both sides are compared, and only when they are equal this side begins to send mails and to run its jobs and webhooks.
4. Let your domain lead here.

Something differs ? Then nothing was switched, and the page says what. After the switch no sync runs by itself any more : it would write old rows over new ones.

Your project at Supabase stays as it was. Delete it there when you are sure.
