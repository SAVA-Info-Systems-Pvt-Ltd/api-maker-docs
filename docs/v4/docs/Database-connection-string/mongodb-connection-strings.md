---
title: "MongoDB Connection String: Format and Examples"
description: "MongoDB connection string (URI): a builder for one server, a replica set or Atlas, authSource, directConnection, mongodb+srv, and what each error means."
keywords: mongodb connection string, mongodb uri, mongodb atlas connection string, connection string builder, MONGODB_URI, spring data mongodb uri, mongodb+srv, connection string example, replica set, authSource, directConnection, MongoDB Atlas, TLS, url encode password, API Maker
---

# MongoDB connection string

A MongoDB connection string is a URL which starts with `mongodb://` or `mongodb+srv://` :

```text
mongodb://user:password@host:27017/?authSource=admin
```

API Maker connects to MongoDB with the official driver of MongoDB, so it takes the connection strings of the [MongoDB manual](https://www.mongodb.com/docs/manual/reference/connection-string/), with their options.

Last updated : 29 December 2026.

## Make yours

Fill in what you know, and pick where you use the string.

--8<-- "docs/v4/common/connection-builder/mongodb.html"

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

## The options you meet first { #options }

| Option | What it does | Without it |
|---|---|---|
| `authSource=admin` | Where the user is defined. Users are most often made in `admin` | With a database in the path, the user is looked for there : `Authentication failed`, with the right password |
| `directConnection=true` | Talks to this one server, and does not ask it for the others of its replica set | The driver goes on to the names the set gives itself, which your computer may not know |
| `replicaSet=rs0` | The name of the replica set, as `rs.status()` shows it | Fine for one server |
| `retryWrites=true&w=majority` | Tries a failed write once more, and waits until most members have it | The defaults of the driver, today the same |
| `tls=true` | An encrypted connection. `mongodb+srv://` has it already | Not encrypted |

`directConnection=true` is for a replica set of one member in Docker, for a tunnel, or to look at one member. Leave it out in production : the app then follows the set when another member takes over.

## MongoDB Atlas

1. In Atlas, press **Connect** on the cluster, then pick **Drivers**. Atlas shows the string, in the `mongodb+srv://` form.
2. Put the password of the database user in place of `<db_password>`, as it is.
3. Add the public IP address of your API Maker server to the **IP access list** of the project. Atlas refuses every other address.

```text
mongodb+srv://app:password@cluster0.abcde.mongodb.net/?retryWrites=true&w=majority
```

## mongosh, Compass, drivers and Spring { #the-same-database-in-mongosh-and-compass }

`mongosh` and MongoDB Compass take the same string as API Maker. Only the password needs [percent-encoding](#special-characters-in-the-password) there.

```text
# mongosh : --username without a password asks for it
mongosh "mongodb+srv://cluster0.abcde.mongodb.net/" --username app

# MongoDB Compass : paste the whole string in the box of a new connection
mongodb://app:password@10.0.0.5:27017/?authSource=admin

# Node.js, Python, Go, C# : every driver takes the same string, often from the environment
MONGODB_URI="mongodb://app:password@10.0.0.5:27017/?authSource=admin"

# Spring
spring.data.mongodb.uri=mongodb://app:password@10.0.0.5:27017/?authSource=admin
```

## Check it before you use it { #check }

```bash
mongosh "mongodb://app:password@10.0.0.5:27017/?authSource=admin" --quiet --eval "db.runCommand({ connectionStatus: 1 }).authInfo.authenticatedUsers"
```

```text
[ { user: 'app', db: 'admin' } ]
```

## A user for your app { #user }

In `mongosh`, as an administrator. `passwordPrompt()` asks for the password, so it is in no history :

```js
use admin
db.createUser({ user: "app", pwd: passwordPrompt(), roles: [{ role: "readWrite", db: "shop" }] })
```

## From Docker, another server or the cloud { #where }

The host is the address **as the program which connects sees it**. The same database has another one from each place.

| The program runs | The host |
|---|---|
| On the same machine as the database | `127.0.0.1` |
| In a container, the database on the machine itself | `host.docker.internal`. On Linux start the container with `--add-host=host.docker.internal:host-gateway` |
| In a container, the database in another one of the same Docker network | The name of the container, or of the Compose service : `mongo`. The port is the one inside, `27017` |
| On another server | The private address of the database, such as `10.0.0.5` |
| Anywhere, the database at a managed service | The name the service shows you |

`127.0.0.1` inside a container is the container itself. This is the usual cause of *connection refused*, with a string which works everywhere else.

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

--8<-- "docs/v4/common/screens/conn-mongodb-secret.html"

--8<-- "docs/v4/common/screens/conn-mongodb-instance.html"

## Common errors

<div class="am-says" markdown>

| What you see | What to check |
|---|---|
| `Authentication failed` | First `authSource=admin`, then the user and the password. The right password gives this error too, when the user is looked for in another database. |
| `not authorized on crm to execute command` | The user has no role in the database the request names : `{ role: "readWrite", db: "crm" }`. |
| `Server selection timeout` | API Maker can reach the server : the firewall, and `bindIp` in `mongod.conf`. A replica set answers with the names of its members : API Maker must reach those names too, or add `directConnection=true` to talk to one member only. |
| A timeout with MongoDB Atlas | The address of your API Maker server is in the IP access list of the cluster. |
| An error about the replica set | `replicaSet` is the name of the replica set, as `rs.status()` shows it. |

</div>

## Related

- [The string for every driver, tried](/v4/docs/Database-connection-string/index.html#mongodb) · [Database error codes compared](/v4/docs/databases/error-codes.html#rights) · [MongoDB to PostgreSQL data types](/v4/docs/databases/mongodb-to-postgresql-data-types.html)
- [REST API for MongoDB](https://apimaker.dev/rest-api/mongodb) · [Secret Management](/v4/docs/secrets/secrets.html) · [Your first API](/v4/docs/getting-started/first-api.html) · [Connection strings in the MongoDB manual](https://www.mongodb.com/docs/manual/reference/connection-string/) · [Install MongoDB in Docker, in one click](https://apimaker.dev/database-installer)
