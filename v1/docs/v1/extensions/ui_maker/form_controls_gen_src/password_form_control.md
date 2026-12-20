---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Password Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Password',
                control: T.EDBMasterFormControl.password,
                path: 'user_password',

                inputPasswordSettings: {
                    jsCode: [{
                        appendTo: T.EDBMasterInputPasswordAppendTo.ngModelChange,
                        code: `
                            console.log(event);
                            console.log(formData);
                            console.log(config);
                            console.log(column);
                        `,
                    }, {
                        appendTo: T.EDBMasterInputPasswordAppendTo.blur,
                        code: `
                            console.log(formData);
                        `,
                    }, {
                        appendTo: T.EDBMasterInputPasswordAppendTo.focus,
                        code: `
                            console.log(formData);
                        `,
                    }]
                }
            }]
        ]
    }
};

```

## Interface Documentation

```typescript
inputPasswordSettings_generated
```
