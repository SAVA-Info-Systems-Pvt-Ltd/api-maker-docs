---
title: "MongoDB Connection String: Format and Examples"
description: "MongoDB connection string format with copy-ready examples: replica sets, MongoDB Atlas, TLS, special characters in passwords and common errors."
keywords: mongodb connection string, mongodb+srv, connection string example, replica set, authSource, directConnection, MongoDB Atlas, TLS, url encode password, API Maker
---

# MongoDB connection string

A MongoDB connection string is a URL which starts with `mongodb://` or `mongodb+srv://` :

```text
mongodb://user:password@host:27017/?authSource=admin
```

API Maker connects to MongoDB with the official driver of MongoDB, so it takes the connection strings of the [MongoDB manual](https://www.mongodb.com/docs/manual/reference/connection-string/), with their options.

Last updated : 27 December 2026.

## Examples

```text
# 1. A MongoDB on the same computer, without users
mongodb://127.0.0.1:27017

# 2. One member of a replica set, reached directly
mongodb://user:password@127.0.0.1:27017/?authSource=admin&replicaSet=rs0&directConnection=true

# 3. A replica set of three servers
mongodb://user:password@db1.example.com:27017,db2.example.com:27017,db3.example.com:27017/?authSource=admin&replicaSet=rs0

# 4. MongoDB Atlas
mongodb+srv://user:password@cluster0.abcde.mongodb.net/?retryWrites=true&w=majority

# 5. TLS, with the certificate of your own authority
mongodb://user:password@db.example.com:27017/?authSource=admin&tls=true&tlsCAFile=/root/certs/ca.pem
```

## The format

```text
mongodb://user:password@host:port/?option=value&option=value
mongodb+srv://user:password@cluster.example.net/?option=value
```

| Part | What it is |
|---|---|
| `mongodb://` | The hosts written out, one or several : `db1:27017,db2:27017`. |
| `mongodb+srv://` | One name which DNS turns into the hosts. MongoDB Atlas gives this form. |
| `user:password@` | The user and its password : see [special characters in the password](#special-characters-in-the-password). |
| `host:port` | `27017` when no port is given. |
| `?options` | Options of the driver : `authSource`, `replicaSet`, `directConnection`, `tls`, `readPreference`, `w`, `maxPoolSize`… |

A database in the path only says where the user is defined, when `authSource` does not. An instance reaches every database its user may read : each request goes to the database it names, and MongoDB refuses what the user may not do there.

## MongoDB Atlas

1. In Atlas, press **Connect** on the cluster, then pick **Drivers**. Atlas shows the string, in the `mongodb+srv://` form.
2. Put the password of the database user in place of `<db_password>`, as it is.
3. Add the public IP address of your API Maker server to the **IP access list** of the project. Atlas refuses every other address.

```text
mongodb+srv://app:password@cluster0.abcde.mongodb.net/?retryWrites=true&w=majority
```

## The same database in mongosh and Compass

`mongosh` and MongoDB Compass take the same string as API Maker. Only the password needs [percent-encoding](#special-characters-in-the-password) there.

```text
# mongosh : --username without a password asks for it
mongosh "mongodb+srv://cluster0.abcde.mongodb.net/" --username app

# MongoDB Compass : paste the whole string in the box of a new connection
mongodb://app:password@10.0.0.5:27017/?authSource=admin
```

## Percent-encode special characters in the password { #special-characters-in-the-password }

- **In API Maker** write the password as it is, even with `@` or `:` in it : API Maker encodes it before it connects. Do not encode it yourself.
- **In `mongosh` and the drivers of MongoDB**, percent-encode the characters which have a meaning in a URL. The MongoDB manual lists `$ : / ? # [ ] @` : `$` is written `%24`.

| Character | In the URL |
|---|---|
| `@` | `%40` |
| `:` | `%3A` |
| `/` | `%2F` |
| `?` | `%3F` |
| `#` | `%23` |
| `[` `]` | `%5B` `%5D` |
| `%` | `%25` |

There the password `p@ss:w0rd` is written `p%40ss%3Aw0rd`.

## TLS

- `mongodb+srv://` turns TLS on by itself.
- With `mongodb://`, add `tls=true`. `tlsCAFile=/path/ca.pem` trusts your own certificate authority.

--8<-- "docs/v4/common/commonText.md:addConnectionString"

## Common errors

| What you see | What to check |
|---|---|
| `Authentication failed` | The user, the password, and `authSource` : the database the user was created in, often `admin`. |
| `not authorized on crm to execute command` | The user has no role in the database the request names : `{ role: "readWrite", db: "crm" }`. |
| `Server selection timeout` | API Maker can reach the server : the firewall, and `bindIp` in `mongod.conf`. A replica set answers with the names of its members : API Maker must reach those names too, or add `directConnection=true` to talk to one member only. |
| A timeout with MongoDB Atlas | The address of your API Maker server is in the IP access list of the cluster. |
| An error about the replica set | `replicaSet` is the name of the replica set, as `rs.status()` shows it. |

## Related

- [REST API for MongoDB](https://apimaker.dev/rest-api/mongodb) · [Secret Management](/v4/docs/secrets/secrets.html) · [Your first API](/v4/docs/getting-started/first-api.html) · [Connection strings in the MongoDB manual](https://www.mongodb.com/docs/manual/reference/connection-string/) · [Install MongoDB in Docker, in one click](https://apimaker.dev/database-installer)
