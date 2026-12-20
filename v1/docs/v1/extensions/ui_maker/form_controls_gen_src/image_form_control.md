---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Image Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example
```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: ' ',
                control: T.EDBMasterFormControl.image,
                imageSettings: {
                    src: 'https://upload.wikimedia.org/wikipedia/commons/thumb/c/c1/Google_%22G%22_logo.svg/480px-Google_%22G%22_logo.svg.png',
                    preview: true,
                    width: '100px',
                    cssClass: 'image-rounded',

                    jsCode: [{
                        appendTo: T.EDBMasterImageAppendTo.click,
                        code: `
                            console.log(column);
                            console.log(config);
                            // column.buttonSettings.disabled = true;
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
imageSettings_generated
```
