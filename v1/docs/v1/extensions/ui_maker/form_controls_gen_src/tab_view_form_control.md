---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Tab View Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                control: T.EDBMasterFormControl.tab_view,
                tabViewSettings: {
                    tabs: [{
                        header: 'Basic Information',
                        fields: [
                            [{
                                label: 'First Name',
                                control: T.EDBMasterFormControl.input,
                                path: 'first_name',
                            }, {
                                label: 'Last Name',
                                control: T.EDBMasterFormControl.input,
                                path: 'last_name',
                            }]
                        ]
                    }, {
                        header: '<b>Other Informatio</b>',
                        fields: [
                            [{
                                label: 'Email',
                                control: T.EDBMasterFormControl.input,
                                path: 'email',
                            }],
                        ]
                    }]
                },
            }],
        ]
    }
};

```

## Interface Documentation

```typescript
tabViewSettings_generated
```
