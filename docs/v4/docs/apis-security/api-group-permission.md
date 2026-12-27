---
title: API Group Permissions
description: Groups are the permission unit of API Maker - which tables, APIs, fields and WebSocket events a caller may use - given to API users and to your own users.
keywords: API group, permissions, group permission, field level permission, read write fields, allSystemApis, groups column, API Maker
---

# API group permissions

A group is a list of what may be called : tables and their APIs, fields readable and writable, custom APIs, system APIs, WebSocket events. An [API user](/v4/docs/apis-security/api-user-permission.html) gets groups ; a person of your users table gets groups through the `groupsColumn` of its [auth provider](/v4/docs/authorization/AMDB.html). A call passes when the API user grants it and, when a person is involved, the person too.

!!! abstract "In short"
    - A group is a list of what may be called : tables and their APIs, fields, custom APIs, system APIs.
    - Give groups to an API user (an app), or to the people of your app through their auth provider.
    - A call passes only when a group allows it : else `403`.

--8<-- "docs/v4/common/screens/sec-group.html"

--8<-- "docs/v4/common/diagrams/token-flow.html"

<div class="am-facts" markdown>

| | |
|---|---|
| Page | `Security → API Group Permissions` : the groups on the left, the tree of the account on the right. |
| Grants | Instances → databases → tables → APIs, and the fields of a table with **R** and **W** ; custom APIs ; system APIs ; WebSocket events. |
| Shortcuts | **All APIs**, **All Fields** and the checkbox of a column check everything below it. New tables and APIs are covered by an "all" grant. |
| Refused with | `403` when no group of the caller grants the API ; a field not readable is absent from the answer, a field not writable is refused on save. |

</div>

<!-- am-video: authorization-basics -->

## Make a group

1. **Add New**, give a unique name, **Save Group**. **Clone** copies an existing group.
2. Open the tree. Each API shows how it is reachable, from its settings : **Public**, **AM-User** (API user token), **DB-User** (person token), **Google**, **Azure**, or **No-Access**.
3. Check the APIs and, under a table, the fields : **R** to read them, **W** to write them.
4. **Save group settings**. **Active API users in this group** shows who has it.

## Give it

- To an API user : the groups list on the [API User Permissions](/v4/docs/apis-security/api-user-permission.html) page.
- To a person : write the group names, comma separated, in the column named by `groupsColumn` of the auth provider. `*` gives the person every group of the API user.

## Good to know

- The pre and post hooks of an API can be limited to some groups : they run only for callers of those groups.
- A filter, a sort, a group or a pipeline which names a field the group may not read is refused with `403`.
- Leave **Aggregate** off for your applications : its caller sends the whole pipeline. Take a few values in a [custom API](/v4/docs/apis-all/schema-apis/auto-generated-schema-based-aggregate-api.html#from-a-custom-api), and write the pipeline there.
- The fields of a group hold on the schema APIs. The [generated APIs](/v4/docs/apis-all/overview.html) (`/api/gen`) follow no schema and give every field : do not grant them on a table whose fields you close. The security report finds the groups which do.
- The [APIs Security Report](/v4/docs/apis-security/api-security-report.html) lists the groups which reach too far.
- Groups go to Git : the same permissions on every environment.

## Related

- [Handle role based permissions](/v4/docs/authorization/handle-role-based-permissions.html) · [API user permissions](/v4/docs/apis-security/api-user-permission.html) · [Auth of database user](/v4/docs/authorization/AMDB.html)
