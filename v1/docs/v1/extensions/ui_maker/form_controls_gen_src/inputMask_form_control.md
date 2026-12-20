---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Input Mask Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Current CTC',
                control: T.EDBMasterFormControl.inputMask,
                path: 'current_ctc',

                inputMaskSettings: {
                    mask: '99:99 aa',
                    autoClear: true,
                    // placeholder: 'HH:MM A',
                    // slotChar: 'HH:MM A',

                    jsCode: [{
                        appendTo: T.EDBMasterInputMaskAppendTo.ngModelChange,
                        code: `
                            console.log(event);
                            console.log(formData);
                            console.log(config);
                            console.log(column);
                        `,
                    }, {
                        appendTo: T.EDBMasterInputMaskAppendTo.complete,
                        code: `
                            console.log('from blur/complete');
                            console.log(formData.current_ctc);
                        `,
                    }, {
                        appendTo: T.EDBMasterInputMaskAppendTo.focus,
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
inputMaskSettings_generated
```
