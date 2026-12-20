---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Color Picker Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example
```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Shirt Color',
                control: T.EDBMasterFormControl.color_picker,
                path: 'shirt_color',

                colorPickerSettings: {
                    jsCode: [{
                        appendTo: T.EDBMasterColorPickerAppendTo.ngModelChange,
                        code: `
                            console.log(event);
                            console.log(formData);
                            console.log(config);
                            console.log(column);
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
colorPickerSettings_generated
```
