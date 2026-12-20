---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Editor Form Control (v1.14.0+)

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [{
            label: 'Current Address',
            control: T.EDBMasterFormControl.editor,
            path: 'current_address',
            editorSettings: {
                // formats: ['background', 'bold', 'color', 'font', 'code', 'italic', 'link', 'size', 'strike', 'script', 'underline', 'blockquote', 'header', 'indent', 'list', 'align', 'direction', 'code-block', 'image', 'video', 'clean'],
                style: {
                    height: '350px',
                }
            }
        }]
    }
};

```

## Interface Documentation

```typescript
editorSettings_generated
```
