---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Input Number Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Current CTC',
                control: T.EDBMasterFormControl.inputNumber,
                path: 'current_ctc',

                inputNumberSettings: {
                    mode: 'currency',
                    currency: 'INR',
                }
            }]
        ]
    }
};

```

## Interface Documentation

```typescript
inputNumberSettings_generated
```
