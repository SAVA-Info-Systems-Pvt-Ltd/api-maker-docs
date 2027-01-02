---
title: Supabase Storage on Your Own Server or S3 Bucket
description: "/storage/v1 of API Maker answers Supabase Storage: buckets, signed URLs, image transformations, TUS, the S3 protocol. Files in a folder or your own S3 bucket."
keywords: supabase storage limit, supabase storage policy example, supabase signed url, supabase storage self hosted, supabase storage alternative, storage v1, buckets, signed url, upload, image transformation, tus, s3 protocol, own s3 bucket, storage pull, api maker
---

# Storage

`/storage/v1` answers the API of Supabase Storage on your own server, on its tables (`storage.buckets`, `storage.objects`) and with their policies. supabase-js's `storage` works unchanged. The files are in a folder of your server, or in your own S3 bucket.

!!! abstract "In short"
    - Buckets, uploads, downloads, lists, moves, copies, removes.
    - Public URLs, signed URLs, signed uploads, image transformations.
    - Resumable uploads (TUS) and the S3 protocol, on the same files.
    - The policies of `storage.objects` decide who reads and writes each file.
    - The files are kept in a folder, or in your own S3 bucket (Amazon S3, R2, B2, Wasabi, Spaces, MinIO).
    - The files of your Supabase project come over with `npx api-maker supabase storage pull`.
    - The buckets of the settings (`[storage.buckets]`) are made and filled at each start, as `supabase start` does.

## Step by step { #steps }

Avatars which everyone may see, and documents for one team only.

**1. Name the buckets** in the [settings of `supabase/`](#buckets-of-the-settings), so every environment gets the same ones :

```toml
[storage.buckets.avatars]
public = true
file_size_limit = "2MiB"
allowed_mime_types = ["image/png", "image/webp"]

[storage.buckets.documents]
public = false
```

A text file sent to `avatars` is refused : `415`, `mime type text/plain is not supported`.

**2. Say who may read a file.** Here each team has a folder named after its id : `documents/1/offer.txt`. The policy compares the folder with the teams of the caller. `is_team_member()` is the function of the page [Policies](policies.md#two-teams).

```sql
create policy "Members read the documents of their team" on storage.objects
  for select to authenticated using (bucket_id = 'documents'
    and public.is_team_member((storage.foldername(name))[1]::bigint));

create policy "Members add documents to their team" on storage.objects
  for insert to authenticated with check (bucket_id = 'documents'
    and public.is_team_member((storage.foldername(name))[1]::bigint));
```

**3. Upload and read**, as a member of team 1, then as somebody else :

```ts
await supabase.storage.from('documents').upload('1/offer.txt', file)
await supabase.storage.from('documents').download('1/offer.txt')

// Lena, of team 2
await supabase.storage.from('documents').download('1/offer.txt')   // 404 NoSuchKey : Object not found
await supabase.storage.from('documents').upload('1/x.txt', file)   // 403 AccessDenied : new row violates row-level security policy
```

**4. Lend a file for a minute.** A signed URL opens one file for whoever has the link :

```ts
const { data } = await supabase.storage.from('documents').createSignedUrl('1/offer.txt', 60)
// 200 for sixty seconds, then 400 InvalidJWT : "exp" claim timestamp check failed
```

**5. Send small pictures.** The avatar has 512 pixels, the app needs 96. Turn it on once, `[storage.image_transformation] enabled = true`, then ask for the size you show :

```ts
supabase.storage.from('avatars').getPublicUrl('maya.png', { transform: { width: 96, height: 96 } })
// 13 KB became 1.8 KB
```

**6. Look at it** on the page **Supabase → Storage** of the panel :

--8<-- "docs/v4/common/screens/sb-storage.html"

## How much may you store ? { #how-much }

There is no quota of a plan. The files take the space of your own disk, or of [your S3 bucket](#your-own-s3-bucket).

| Limit | Where it is set |
|---|---|
| One file, for the whole project | `[storage] file_size_limit` : `"50MiB"`, unless you say more |
| One file, for one bucket | `file_size_limit` of the bucket. Never more than the project's |
| The kinds of files | `allowed_mime_types` of the bucket |
| What a web server in front lets through | Nginx stops at 1 MB : set [`client_max_body_size`](production.md#limit). Caddy has no such limit |

This query says how much each bucket holds now :

```sql
select bucket_id, count(*) as files, pg_size_pretty(sum((metadata ->> 'size')::bigint)) as size
from storage.objects group by bucket_id;
```

## What is answered

| Part | Done |
|---|---|
| Buckets : list, read, create, update, empty, delete ; size and type limits | Yes |
| Objects : upload (`x-upsert`), update, download, info, list (`listV2()` too), move, copy, remove | Yes |
| Public URLs, signed URLs (one or many), signed uploads : a link for an upload is made for who may write there, and its holder needs no key | Yes |
| Errors : Storage's own (`NoSuchKey`, `NoSuchBucket`, `KeyAlreadyExists`, `AccessDenied`…) | Yes |
| Image transformations (`/render/image/public/…`, `/render/image/authenticated/…`, signed) | Yes |
| Resumable uploads : TUS 1.0.0 at `/upload/resumable` | Yes |
| The S3 protocol at `/storage/v1/s3` | Yes |
| Older versions of a file, files which go by themselves after some days | No. The answers are the ones of a Supabase where this is off |
| Analytics buckets, vector buckets | No. pgvector in the database works |

## How a file is served { #served }

- **Parts of a file** : a request with `Range` gets that part (`206`), so a video starts in the middle and a download goes on where it stopped.
- **Files which did not change** : `ETag` and `Last-Modified` are sent, and a browser which has the file gets `304`, without its bytes.
- **HTML is shown as text** : a page somebody uploads never runs in the browser of somebody else, at the address of your project. Supabase does the same.
- `cacheControl` of the upload is the `Cache-Control` of the file. `?download` makes the browser save it.

## Which policies a call needs { #policies }

The policies of `storage.objects` decide, as on Supabase. This is what each call needs, for the role of who calls :

| Call | Policies |
|---|---|
| `upload(path, file)`, `createSignedUploadUrl(path)` | `insert` |
| `upload(path, file, { upsert: true })` | `insert` and `select` ; `update` too, when the file is there |
| `update(path, file)` | `insert`, `update` and `select` |
| `download`, `list`, `info`, `createSignedUrl` | `select` ; none for the public URL of a public bucket |
| `move` | `update` and `select` |
| `copy` | `insert` and `select` |
| `remove` | `delete` and `select` |

The secret key passes every policy.

## Buckets of the settings { #buckets-of-the-settings }

`[storage.buckets.<name>]` in the settings of `supabase/` makes a bucket, as `supabase start` does :

```toml
[storage.buckets.avatars]
public = true
file_size_limit = "5MB"
allowed_mime_types = ["image/png", "image/jpeg"]
objects_path = "./avatars"
objects_metadata_path = "./avatars.json"
```

| Setting | What it does |
|---|---|
| `public` | Everybody reads its files. Not written : a new bucket is private, and a bucket which is there keeps what it has |
| `file_size_limit` | The largest file : `"5MB"`, `"50MiB"`. Not written : `[storage] file_size_limit` |
| `allowed_mime_types` | The kinds of files it takes : `"image/png"`, `"image/*"`. None : every kind |
| `objects_path` | A folder of `supabase/` : its files go into the bucket, under their path in the folder. A file with the same path is replaced |
| `objects_metadata_path` | A JSON file of `supabase/` which gives files their metadata : `{ "ann.png": { "owner": "ann" } }` |

At each start the engine makes the buckets which are not there, and sets the others as the settings say. A file which is there with the same bytes, kind and metadata is left as it is. The log says what was done : `Creating Storage bucket: avatars`, `Uploading: supabase/avatars/ann.png => avatars/ann.png`.

A setting it can not follow is said in the log, and nothing is changed : a bucket larger than `[storage] file_size_limit`, a name Storage does not take, metadata for a file which is not there. A file the bucket does not take stops the upload there, with Storage's own words.

## Where the files are kept

Each file has a row in `storage.objects`, and bytes in a place of its own. The row comes with your database. The bytes do not : see [Bring the files of your Supabase project](#bring-the-files-of-your-supabase-project).

| `[storage] backend` | Where the bytes go |
|---|---|
| `"folder"` (the default) | A folder : `api_maker/data/storage/`, or the one `[storage] folder` names. |
| `"s3"` | A bucket of Amazon S3, or of any store which speaks S3 : Cloudflare R2, Backblaze B2, Wasabi, DigitalOcean Spaces, MinIO. |

Each version of a file is one file, or one object : `<bucket>/<name>/<version>`, as Supabase keeps it. Uploads in progress and transformed images stay in the folder, whatever the backend.

The panel's **Supabase → Storage** page shows where the files are kept. It never shows the keys of a bucket.

## Your own S3 bucket

```toml
[storage]
backend = "s3"

[storage.s3]
bucket = "my-app-files"
region = "eu-central-1"                                    # Amazon S3 : the address comes from the region
# endpoint = "https://<account id>.r2.cloudflarestorage.com" # another store : its address
access_key_id = "env(STORAGE_S3_ACCESS_KEY_ID)"
secret_access_key = "env(STORAGE_S3_SECRET_ACCESS_KEY)"
# prefix = "files/"                                        # a folder of the bucket for the files
# force_path_style = true                                  # MinIO, and stores which want the bucket in the path
```

| Key | What it is |
|---|---|
| `bucket` | The bucket. Required. |
| `region` | Its region. Default `us-east-1`. |
| `endpoint` | The address of the store. Default : Amazon S3 of the region. |
| `access_key_id`, `secret_access_key` | The keys, from the environment (`env(NAME)`). Never write a key in `config.toml`. |
| `session_token` | For short-lived keys of AWS. Optional. |
| `prefix` | A folder of the bucket the files go below. Optional. |
| `force_path_style` | `true` when the store wants the bucket in the path (MinIO). Default `false`. |

- The keys need to read, write, list and delete in the bucket : `s3:GetObject`, `s3:PutObject`, `s3:ListBucket`, `s3:DeleteObject`, `s3:AbortMultipartUpload`.
- `npx api-maker doctor` checks that the bucket answers to its keys.

**A self-hosted Supabase on S3** keeps its files in its bucket, below the tenant's folder : `<tenant>/<bucket>/<name>/<version>`. Point API Maker at the same bucket, with `prefix = "<tenant>/"`, and nothing is copied. The tenant is the `TENANT_ID` of your storage service (`stub` in Supabase's docker-compose), or `storage-single-tenant` when it has none.

## Image transformations

With `[storage.image_transformation] enabled = true`, `getPublicUrl(path, { transform })`, `createSignedUrl(path, expires, { transform })` and `download(path, { transform })` give the image resized : `width`, `height`, `resize` (`cover`, `contain`, `fill`), `quality`, `format` (`origin` keeps the file's own). A transformed image is kept, so the next request is read, not made again. What nobody asked for in 30 days goes, and so does everything of a file you remove. The size limits are Supabase's. In [API Maker Cloud](cloud.md) it is on without the setting, as at supabase.com. `enabled = false` turns it off.

- `cover` keeps the middle. `&gravity=no` in the address keeps the top, `so`, `ea`, `we` the other sides, `nowe` and the like the corners.
- It reads JPEG, PNG, WebP, GIF and SVG. A GIF or a WebP which moves goes on moving. An SVG stays an SVG, without its scripts.
- A browser which takes WebP gets WebP. AVIF is not written : WebP comes in its place.

## Resumable uploads

`/storage/v1/upload/resumable` speaks TUS 1.0.0, as Supabase's guide and `tus-js-client` use it (`creation`, `creation-with-upload`, `termination`, `expiration`). `Upload-Metadata` names `bucketName`, `objectName`, `contentType`, `cacheControl` ; `x-upsert` replaces a file. The bucket, its size limit and its types are checked, and whether the caller may write the file (the policies of `storage.objects` decide) before a byte is kept. An upload not finished is kept a day, and is its caller's own.

## The S3 protocol

`/storage/v1/s3` answers S3 as AWS's SDKs, `aws s3`, rclone and boto3 speak it to a Supabase project (`forcePathStyle`, the region `local`) : buckets (list, make, head, delete), objects (list v2, get with a range, head, put, copy, delete one or many), uploads in parts. A request is signed with Signature Version 4 :

| Credentials | Who calls |
|---|---|
| The access keys of the project (`S3_PROTOCOL_ACCESS_KEY_ID`, `S3_PROTOCOL_ACCESS_KEY_SECRET` of `npx api-maker supabase status -o env`) | the service role : no policy applies |
| The project's name as the access key, its anon key as the secret, the user's JWT in `x-amz-security-token` | the user : the policies of `storage.objects` decide |

The files are the ones of `/storage/v1` : the same tables, the same bytes. The errors are S3's (`NoSuchKey`, `NoSuchBucket`, `SignatureDoesNotMatch`, `AccessDenied`).

## Bring the files of your Supabase project

When you move a project, the copy of the database brings the rows of `storage.objects` : the buckets and the list of files. The bytes stay with Supabase. Until they come, a file is listed, but its download answers `404 NoSuchKey`.

One command brings them :

```bash
SUPABASE_SECRET_KEY=<the secret key of your Supabase project> \
  npx api-maker supabase storage pull --from https://<project-ref>.supabase.co
```

- It reads the list of files in your database.
- It downloads each file from Supabase with the secret key, as supabase-js does.
- It keeps each file under the version its row names : the rows do not change.
- The files go where `[storage] backend` says : the folder, or your S3 bucket.
- Run it again at any time : files already here are skipped.

| Option | What it does |
|---|---|
| `--from` | The address of the Supabase project. Required. A local one : `http://127.0.0.1:54321` (when the engine of the project uses that port too, stop it first : the command refuses its own engine). |
| `--key` | Its secret key (or its `service_role` key). Default : `SUPABASE_SECRET_KEY`, else `SUPABASE_SERVICE_ROLE_KEY`. |
| `--bucket` | Only these buckets : `--bucket avatars,documents`. |
| `--dry-run` | Says which files would come. Copies nothing. |
| `--force` | Brings every file again, even the ones already here. |
| `--parallel` | How many files come at a time, from 1 to 32. Default 4. |

Each file gets one line :

| Line | What it means |
|---|---|
| `copied` | The file came. |
| `missing` | Supabase has no such file. Its row names bytes which are nowhere. |
| `changed` | Someone uploaded it again on Supabase after you copied the database. Copy the database again, then pull again. |
| `failed` | It could not come : the network, the key. Run the command again. |

The command ends with the code `1` when a file is missing, changed or failed, so a script can tell.
