---
title: Multi Tenant Instance Updated API
description: Drop the connection pools of a tenant on every API Maker server after its connection string changed, with the multi tenant instance updated system API.
keywords: multi tenant, tenant connection string changed, connection pool, multiTenantInstanceUpdated, API Maker system API
---

# Multi tenant instance updated

Call it when the connection string of a tenant of a [multi-tenant](/v4/docs/features/multi-tenant.html) instance changes in the tenants table : every server drops the connection pools of that tenant and the cached answers of the instance and of the tenants table, so the next request of the tenant reads its row again and connects to the new database.

!!! info "Part of API Maker Enterprise"
    This page is about [API Maker Enterprise](/v4/docs/enterprise/index.html), which you get on AWS, Google Cloud and Azure Marketplace.

<div class="am-facts" markdown>

| | |
|---|---|
| Method | <span class="am-method am-method--post">POST</span> |
| URL | `/api/system-api/admin/multi-tenant-instance-updated` : `admin` is the user path of your account |
| Body | `{ instanceName, username }` or an array of them |
| Answer | `data` : one answer per item, `{ success, data }` |
| From code | [`g.sys.system.multiTenantInstanceUpdated`](#from-code) |

</div>

## The call

```json title="Body : one tenant of one instance"
{ "instanceName": "crm", "username": "acme" }
```

```json title="Body : several"
[ { "instanceName": "crm", "username": "acme" }, { "instanceName": "billing", "username": "acme" } ]
```

```json title="Answer"
{
    "success": true,
    "statusCode": 200,
    "data": [
        { "success": true, "data": true },
        { "success": false, "data": false, "error": { "code": 400, "message": "Instance 'billing' is not a multi tenant structure instance." } }
    ]
}
```

- Each item is answered on its own : an unknown instance (404) or an instance which is not multi-tenant (400) does not stop the other items.
- Both fields are required.
- Until this API is called, the servers keep using the pools they have. For PostgreSQL, the pools of every database of the tenant are dropped.

## From code

=== "TypeScript"

    ```typescript
    await g.sys.system.multiTenantInstanceUpdated({ instanceName: 'crm', username: 'acme' });
    ```

=== "Python"

    ```python
    await g.sys.system.multi_tenant_instance_updated('crm', 'acme')
    ```

=== "PHP"

    ```php
    $g->sys->system->multiTenantInstanceUpdated('crm', 'acme');
    ```

=== "C#"

    ```csharp
    await g.Sys.System.MultiTenantInstanceUpdated(new MultiTenantInstanceUpdated("crm", "acme"));
    ```

=== "Go"

    ```go
    if _, err := g.Sys.System.MultiTenantInstanceUpdated(am.MultiTenantInstanceUpdated{InstanceName: "crm", Username: "acme"}); err != nil {
    	return nil, err
    }
    ```

=== "Rust"

    ```rust
    g.sys.system.multi_tenant_instance_updated(MultiTenantInstanceUpdated::new("crm", "acme"))?;
    ```

=== "Java"

    ```java
    g.sys.system.multiTenantInstanceUpdated(new MultiTenantInstanceUpdated("crm", "acme"));
    ```

=== "Kotlin"

    ```kotlin
    g.sys.system.multiTenantInstanceUpdated(MultiTenantInstanceUpdated("crm", "acme"))
    ```

### Several instances at once

Several instances or tenants at once, each item answered on its own:

=== "TypeScript"

    ```typescript linenums="1"
    const output = await g.sys.system.multiTenantInstanceUpdated([
        { instanceName: 'crm', username: 'acme' },
        { instanceName: 'billing', username: 'acme' },
    ]);
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "Python"

    ```python linenums="1"
    output = await g.sys.system.multi_tenant_instances_updated([
        MultiTenantInstanceUpdated('crm', 'acme'),
        MultiTenantInstanceUpdated('billing', 'acme'),
    ])
    # [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "PHP"

    ```php linenums="1"
    $output = $g->sys->system->multiTenantInstancesUpdated([
        new MultiTenantInstanceUpdated('crm', 'acme'),
        new MultiTenantInstanceUpdated('billing', 'acme'),
    ]);
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "C#"

    ```csharp linenums="1"
    var output = await g.Sys.System.MultiTenantInstancesUpdated([
        new MultiTenantInstanceUpdated("crm", "acme"),
        new MultiTenantInstanceUpdated("billing", "acme"),
    ]);
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "Go"

    ```go linenums="1"
    output, err := g.Sys.System.MultiTenantInstancesUpdated([]am.MultiTenantInstanceUpdated{
    	am.MultiTenantInstanceUpdated{InstanceName: "crm", Username: "acme"},
    	am.MultiTenantInstanceUpdated{InstanceName: "billing", Username: "acme"},
    })
    if err != nil {
    	return nil, err
    }
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "Rust"

    ```rust linenums="1"
    let output = g.sys.system.multi_tenant_instances_updated(vec![
        MultiTenantInstanceUpdated::new("crm", "acme"),
        MultiTenantInstanceUpdated::new("billing", "acme"),
    ])?;
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "Java"

    ```java linenums="1"
    var output = g.sys.system.multiTenantInstancesUpdated(List.of(
        new MultiTenantInstanceUpdated("crm", "acme"),
        new MultiTenantInstanceUpdated("billing", "acme")
    ));
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    val output = g.sys.system.multiTenantInstancesUpdated(listOf(
        MultiTenantInstanceUpdated("crm", "acme"),
        MultiTenantInstanceUpdated("billing", "acme"),
    ))
    // [{ success: true, data: true }, { success: false, data: false, error: { code: 404, message: "..." } }]
    ```

--8<-- "docs/v4/common/commonText.md:sysFooter"
