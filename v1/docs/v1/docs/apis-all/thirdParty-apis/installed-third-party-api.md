---
title: Third Party APIs (deprecated)
description: Third party APIs are bundles of APIs installed from the API Maker store into an account, called under /api/third-party - deprecated and removed in API Maker v4, kept here for the projects which still use them.
keywords: third party API, API Maker store, installed API bundle, deprecated, API Maker
---

# Third party APIs

!!! deprecated "Deprecated : removed in API Maker v4"
    Third party APIs and the API Maker store are deprecated. They keep working in v3 for the projects which installed bundles, and the pages of the admin panel are grouped under **Deprecated Features**. New projects should write the same code as [custom APIs](/v1/docs/apis-all/custom-apis/user-created-custom-api.html) and [utility classes](/v1/docs/utility-class/utility-class.html), which the local client and Git share between projects.

A third party API is one API of a **bundle** published on the [API Maker store](/v1/docs/apis-all/thirdParty-apis/am-store.html) : a version of the bundle is installed into the account, and its APIs answer under the account like custom APIs.

<div class="am-facts" markdown>

| | |
|---|---|
| URL | `/api/third-party/<user-path>/<bundle>/<version>/<path of the API>` |
| Method | the method of the API in the bundle |
| Settings | caching, encrypted payloads, access type and auth providers per API : [Third party API settings](/v1/docs/settings/thirdPartyApiSettings.html) |
| Hooks | pre and post hooks per API |
| Secrets | the keys the bundle needs live in the secret of the account, under the names the bundle documents |

</div>

## Install a bundle

1. `Utility → AM Store` (under Deprecated Features on the dashboard) lists the published bundles.
2. Open a bundle, pick a version and click **Install API Version**. The npm dependencies of the version are added to the sandbox.
3. The APIs appear on `API Info → Third Party API`, in a tree per bundle and version, each with its method, name and path.

## Use an API

- Test it on the API testing page (the vial icon) : headers, query params, body, response and logs, with the code of the API readable next to it.
- Call it over HTTP with the token of an API user whose group grants the bundle.
- Validate a body against the schema the bundle declares with [is valid data for third party API](/v1/docs/apis-all/system-apis/system-generated-is-valid-data-for-third-party-api.html).
- Reset its cache with [reset third party API cache](/v1/docs/apis-all/system-apis/system-generated-reset-redis-cache-third-party-api.html).

## Uninstall

- The library dialog of the store uninstalls a version. Reverting the YAML file of the bundle in Git brings it back, with its utility classes.

![Packages in the store](../../img/ThirdParty-apis/appStorePackageSelection.png)

![Library details](../../img/ThirdParty-apis/library-details.png)

![Installed packages](../../img/ThirdParty-apis/listOfInstalledPackage.png)
