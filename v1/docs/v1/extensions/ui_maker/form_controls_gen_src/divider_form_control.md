---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Divider Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example
```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                control: T.EDBMasterFormControl.divider,
                dividerSettings: {
                    align: 'top',
                    type: 'solid',
                    dividerText: 'General Settings',
                    // style: {
                    //     color: 'red',
                    //     backgroundColor: 'yellow',
                    //     fontSize: '26px',
                    // }
                }
            }]
        ]
    }
};

```


## Interface Documentation

```typescript
dividerSettings_generated
```
