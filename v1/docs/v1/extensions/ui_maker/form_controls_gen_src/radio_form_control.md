---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Radio Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                control: T.EDBMasterFormControl.radio,
                path: 'favourite_subject',

                radioSettings: {
                    displayInCenter: true,
                    displayType: 'inline',
                    options: [{
                        label: 'Hindi',
                        value: 'HINDI'
                    }, {
                        label: 'English',
                        value: 'ENGLISH'
                    }, {
                        label: 'Gujarati',
                        value: 'GUJARATI'
                    }]
                }
            }],
        ]
    }
};

```

## Interface Documentation

```typescript
radioSettings_generated
```
