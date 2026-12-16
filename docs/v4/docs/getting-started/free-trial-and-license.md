---
title: License of API Maker, Open Source and Enterprise
description: API Maker is open source under the Apache License 2.0 and needs no license key. How the license of API Maker Enterprise works on AWS, Google Cloud and Azure.
keywords: API Maker license, open source license, Apache License 2.0, free, API Maker Enterprise license, license key, HTTP 402, APIs paused, Licenses page, AWS License Manager, API Maker
---

# License

**API Maker is free and open source**, under the [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0). There is no license key, no trial and no limit : use it at home, at work, and in the products you sell, on as many servers as you like. You can skip the rest of this page.

The rest is about **[API Maker Enterprise](/v4/docs/enterprise/index.html)**, which AWS, Google Cloud and Azure Marketplace sell.

!!! abstract "In short"
    - Your cloud sells Enterprise, bills it, and confirms the license of each server. There is no key to paste.
    - When the cloud says no, the server goes on for 7 days after the last yes. Then its APIs pause, and callers get HTTP `402`.
    - The admin panel, your data and your settings always stay. Nothing is deleted.

## How a server confirms its license { #a-server-from-a-cloud-marketplace }

A server started from the Enterprise image of a marketplace asks the cloud it runs on. It never sends anything of yours to us.

| Cloud | What it asks |
|---|---|
| AWS Marketplace | AWS License Manager, with the IAM role of the server |
| Google Cloud Marketplace | The identity of the VM, which Google signs |
| Azure Marketplace | The attested document of the virtual machine |

`Dashboard → Licenses` shows what the cloud said, for each server. **Check again** asks at once. What each cloud needs, and what to check when it says no : [API Maker on cloud marketplaces](/v4/docs/getting-started/cloud-marketplaces.html).

## When the license is not confirmed

The APIs, the web sockets, the schedulers and the SSR websites of the server pause, 7 days after the last valid answer. An outage of the license service of a cloud stops nobody at once. The panel says so in its header, then opens **Licenses**.

Every API of the server answers **HTTP `402`** :

```json
{
  "success": false,
  "statusCode": 402,
  "data": null,
  "errors": [
    {
      "code": 402,
      "reason": "AWS_LICENSE",
      "message": "The APIs of this server are paused because its AWS Marketplace license could not be confirmed. Please contact the administrator of this service."
    }
  ],
  "warnings": null
}
```

`reason` says which license : `AWS_LICENSE`, `GCP_LICENSE` or `AZURE_LICENSE`.

- A web socket client of an account is refused.
- A visitor of an SSR website gets a short page : "This website is paused". It names no product.
- The schedulers of the accounts do not run. With several servers, a server with a good license takes them over.
- The APIs start again as soon as the cloud confirms the license, without a restart.

## You have a license key already ? { #license-key }

A server of API Maker Enterprise which was not started from a marketplace takes a license key. Open `Dashboard → Licenses`, paste the key of the server and press **Set Key** : the status shows `PENDING`, then `VALID`. Each server needs a key of its own.

For anything about your key, write to [{{ am.contact }}](mailto:{{ am.contact }}).
