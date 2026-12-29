---
title: API Maker Enterprise on Cloud Marketplaces
description: Start API Maker Enterprise from AWS, Google Cloud or Azure Marketplace - the ports, the first sign-in, the license your cloud bills, and what to check.
keywords: API Maker AWS Marketplace, AMI, EC2, AWS License Manager, IAM role, Google Cloud Marketplace, Compute Engine, Microsoft Marketplace, Azure Marketplace, Azure virtual machine, hourly plan, machine image, first password, instance ID, API Maker
---

# API Maker Enterprise on cloud marketplaces

[API Maker Enterprise](/v4/docs/enterprise/index.html) runs from a machine image of **AWS Marketplace**, **Google Cloud Marketplace** or **Azure Marketplace** (Microsoft Marketplace). You start a server from the image in your own cloud account, and the cloud bills the license with the server. There is no key to paste.

!!! abstract "In short"
    - Start a server from the API Maker Enterprise image of your marketplace : 2 GB of memory or more.
    - Allow TCP `80` (the admin panel), `8080` (the APIs) and `8081` (the web sockets). Add `443` for HTTPS.
    - About a minute after the first boot, open `http://<the public address of the server>/`.
    - Sign in as `admin@admin.com` or `root@root.com`. The first password is the ID of the server. It works once : choose your own at once.
    - The cloud bills the license. **Licenses** shows what the cloud said.

<div class="am-facts" markdown>

| | |
|---|---|
| Since | API Maker v4.7.0 |
| Clouds | AWS Marketplace, Google Cloud Marketplace, Microsoft Marketplace |
| The image | Ubuntu LTS, Docker, Redis, the Oracle Instant Client and API Maker. No data, no secret, no password |
| First password | The ID of the server. It works once |
| Ports | `80` the admin panel, `8080` the APIs, `8081` the web sockets, `443` HTTPS, `22` SSH |
| License | Billed by the cloud. No key to paste |

</div>

## Start a server

1. In your marketplace, choose API Maker and start a server from its image. Give it 2 GB of memory or more.
2. Allow these ports to come in : TCP `80`, `8080` and `8081`, and `22` for SSH. Add `443` when you use a domain.
3. Wait about a minute. At its first boot, the server makes everything of its own : the secrets of API Maker, the password of its Redis, its swap, its network settings and its first password. Then API Maker starts.
4. Open `http://<the public address of the server>/` in your browser.

No two servers share a secret or a password, even when they come from the same image.

## The first sign in { #first-sign-in }

Two users are ready :

| User | Signs in to |
|---|---|
| `admin@admin.com` | Your APIs : the databases, the code, the settings of your account |
| `root@root.com` | The installation : its accounts, its users and its servers |

Their first password is the ID of the server :

| Cloud | The first password |
|---|---|
| AWS | The ID of the EC2 instance, `i-…`, in the EC2 console |
| Google Cloud | The password your deployment shows. Without one, the ID of the VM : a number, in the details of the VM |
| Microsoft Azure | The ID of the virtual machine, `vmId` : the **JSON View** of the virtual machine in the Azure portal, or `az vm show --query vmId` |

**It works once.** After you sign in, the admin panel shows **Choose Your Password**. Type a password of your own. Until you do, every page, API and web socket of the panel answers `403` : "Please choose a password of your own first". The first password again is refused. Do the same for the other user.

Over SSH, `sudo cat /root/config/first-sign-in.txt` says how to sign in, and `sudo journalctl -u api_maker_first_boot` shows the first start.

## Your first API { #first-api }

The server has no database of yours yet. Three steps bring its tables online. SQL Server is the example here : Oracle, MySQL, MariaDB, PostgreSQL and MongoDB go the same way.

**1. Put the connection string into the secret.** **Security → Secret Management**, the default secret, below `connectionString`. The [page of your database](/v4/docs/Database-connection-string/sqlserver-connection-strings.html) has a box which writes the string for you :

--8<-- "docs/v4/common/screens/conn-sqlserver-secret.html"

**2. Add the instance.** **Development → Instance API (DB API)**, **+**, pick the key of the secret, then **Test Instance** :

--8<-- "docs/v4/common/screens/conn-sqlserver-instance.html"

**3. Call it.** Every table has its APIs now. Get a token, then read a table :

```sh
AM=http://<the public address of the server>:8080

TOKEN=$(curl -s -X POST "$AM/api/system-api/admin/token" \
  -H "Content-Type: application/json" \
  -d '{"u": "default", "p": "<its password in the secret>"}' | jq -r .data.token)

curl "$AM/api/gen/admin/<instance>/<database>/<table>?limit=3" -H "x-am-authorization: $TOKEN"
```

`default` is the API user every account has. Give each app [an API user of its own](/v4/docs/authorization/handle-role-based-permissions.html), with only the tables it needs. Then [Before you go live](/v4/docs/security/go-live.html).

A database in the same cloud network needs no public address : use its private one in the string, and let its firewall take the address of this server.

## The license

The license key of a marketplace server names its marketplace. API Maker asks its cloud whether the license is good. It sends nothing of yours to SAVA.

### AWS Marketplace

You buy a contract : a number of servers, for 1, 12, 24 or 36 months. Each running server takes one server of the contract from AWS License Manager, and keeps it while it runs. A stopped server gives it back.

The server needs an **IAM role** (an instance profile) which may ask AWS License Manager. Give the EC2 instance a role with this policy :

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "license-manager:CheckoutLicense",
      "license-manager:ExtendLicenseConsumption",
      "license-manager:CheckInLicense",
      "license-manager:GetLicense",
      "license-manager:ListReceivedLicenses"
    ],
    "Resource": "*"
  }]
}
```

The server also needs to reach `license-manager.<region>.amazonaws.com` over HTTPS. The log of the server says each
answer of AWS once, when it changes.

**Licenses** shows `AWS Marketplace` instead of a key, then the contract : "3 servers in the contract, until 1 Dec 2027." When AWS says no, it shows what AWS said and what to check :

| What AWS said | What to check |
|---|---|
| `AWS_NOT_EC2` | The server is not an EC2 instance, or its metadata is off |
| `AWS_NO_ROLE` | The instance has no IAM role : add one with the policy above |
| `AWS_ACCESS_DENIED` | The role may not ask AWS License Manager : add the policy above |
| `AWS_NO_LICENSE_MANAGER` | AWS License Manager was never set up in this AWS account (AWS says "Service role not found") : open the [AWS License Manager console](https://console.aws.amazon.com/license-manager/home) once, then press **Check again** |
| `AWS_NO_ENTITLEMENT` | No contract, an ended one, or every server of it is running |
| `AWS_REFUSED` | Another answer of AWS : it is shown as AWS gave it |

### Google Cloud Marketplace

Google bills each VM by the hour, with the license of the image. The VM proves where it comes from with its identity, which Google signs. So the VM needs a **service account**.

**Licenses** shows `Google Cloud Marketplace` instead of a key, then the VM : "VM api-maker-1 (shop-prod, asia-south1-a)." When the identity of the VM does not confirm the license :

| What was said | What to check |
|---|---|
| `GCP_NOT_GCE` | The server is not a Compute Engine VM |
| `GCP_NO_SERVICE_ACCOUNT` | The VM has no service account : give it one |
| `GCP_NOT_MARKETPLACE` | The VM was not made from the image of Google Cloud Marketplace |

### Microsoft Marketplace

Azure bills API Maker Enterprise by the hour, with the virtual machine.

The virtual machine proves its plan with its attested document, which Microsoft signs. **Licenses** shows `Microsoft Marketplace` instead of a key, then the plan : "Hourly plan, VM d3e0e374-…." When the document does not confirm the hourly plan :

| What was said | What to check |
|---|---|
| `AZURE_NOT_AZURE` | The server is not an Azure virtual machine |
| `AZURE_NOT_MARKETPLACE` | The virtual machine was not deployed from the API Maker offer |

## When the cloud says no

Nothing stops at once. A new server works for [7 days](/v4/docs/getting-started/free-trial-and-license.html) before its first good answer, and a server keeps its APIs for 7 days after its last good answer. Then its APIs, web sockets, schedulers and SSR websites pause, like a server without a key. The admin panel and your data stay.

Callers get HTTP `402` with the reason `AWS_LICENSE`, `GCP_LICENSE` or `AZURE_LICENSE`. Its `buyUrl` opens the marketplace of the server, never another store.

Fix what **Licenses** says, then press **Check again**. The APIs start again at once, without a restart.

## HTTPS and a domain

Point your domain at the address of the server, allow TCP `443`, and set the domain on the **Web Server** page of the admin panel : the [built-in web server](/v4/docs/features/built-in-web-server.html) gets its certificate.

The admin panel follows the address you open it with. A server without a fixed address gets a new one when it starts again : keep one with an Elastic IP on AWS, a static external IP on Google Cloud, or a static public IP on Azure.
