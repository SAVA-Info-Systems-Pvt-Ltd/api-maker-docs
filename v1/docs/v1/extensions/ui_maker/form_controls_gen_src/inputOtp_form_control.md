---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Input OTP Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example
```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Login PIN',
                control: T.EDBMasterFormControl.inputOtp,
                path: 'login_pin',

                inputOtpSettings: {
                    length: 6,
                    integerOnly: true,
                    mask: true,
                }
            }],
        ]
    }
};

```


## Interface Documentation

```typescript
inputOtpSettings_generated
```
