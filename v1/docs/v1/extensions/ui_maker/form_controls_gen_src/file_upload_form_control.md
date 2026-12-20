---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# File Upload Form Control

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 Upload files API should return array of objects as shown below.<br/>

```typescript
// Upload file should return this type of response.
[{
    "originalName": "photo1.jpeg",
    "uploadPath": "/dev/profiles"
}, {
    "originalName": "photo2.jpeg",
    "uploadPath": "/dev/profiles"
}];
```

👉 Download file API should return base64 of file. This API will also be used for file preview.<br/>
👉 Remove file API should remove file from storage. It will receive below type of object.<br/>

```typescript
// Remove file request payload.
{
    "originalName": "photo1.jpeg",
    "uploadPath": "/dev/profiles"
}
```

## Example

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Profile Photo',
                control: T.EDBMasterFormControl.file_upload,
                path: 'profile_photo',
                fileUploadSettings: {
                    // :userPath = it will be replaced with admin user path by master page automatically.
                    // :beHostPort = it will be replaced with API Maker backend's protocol and host and port automatically. ex : https://example.com
                    uploadApiUrl: ':beHostPort/api/custom-api/:userPath/upload-file-test?category=profile_photo',
                    downloadApiUrl: ':beHostPort/api/custom-api/:userPath/download-file-test?category=profile_photo',
                    removeApiUrl: ':beHostPort/api/custom-api/:userPath/remove-file-test?category=profile_photo',
                    multiple: true,

                    fileLimit: 3,
                }
            }]
        ]
    }
};

```

## Interface Documentation

```typescript
fileUploadSettings_generated
```
