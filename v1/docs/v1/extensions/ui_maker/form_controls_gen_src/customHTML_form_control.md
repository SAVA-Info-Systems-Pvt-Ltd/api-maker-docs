---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Custom HTML In Form

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example
```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                control: T.EDBMasterFormControl.customHTML,
                customHTMLSettings: {
                    htmlCode: `
                        <h1 style="margin: 0;">Hello world</h1>
                    `
                }
            }]
        ]
    }
};

```


## Interface Documentation

```typescript
customHTMLSettings_generated
```
