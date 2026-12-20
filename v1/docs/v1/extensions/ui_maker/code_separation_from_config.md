---
title: Code Separation from Config
description: Best practices for keeping logic code separate from UI configuration files.
keywords: code, separation, from, config, UI Maker, deprecated, grid, form, JSON configuration, API Maker
---

# Code Separation From Config

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 By using this feature we can make config file small and more managable.<br/>

## Call function from main file.

![2Ffirst_name_blur_from_main_file](/v1/extensions/img/first_name_blur_from_main_file.webp){ width="1087" height="528" srcset="/v1/extensions/img/first_name_blur_from_main_file-800.webp 800w, /v1/extensions/img/first_name_blur_from_main_file.webp 1087w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
<br/>

```typescript
let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{ // field
                label: 'First Name',
                control: T.EDBMasterFormControl.input,
                path: 'name',
                inputTextSettings: {
                    jsCode: [{
                        appendTo: T.EDBMasterInputTextAppendTo.blur,
                        code: `userUtils.Main.first_name_blur`, // 👈 Call function like this.
                    }],
                }
            }]
        ]
    }
};

```

## Call function from common utilities

👉 These functions are common across UI Pages, you can call them from any page.<br/>
👉 You can click on this icon to open page to manage common utilities.<br/>

![2Ffirst_name_blur_from_main_file](/v1/extensions/img/common_utility_navigation.webp){ width="1060" height="182" srcset="/v1/extensions/img/common_utility_navigation-800.webp 800w, /v1/extensions/img/common_utility_navigation.webp 1060w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
<br/>

![2Ffirst_name_blur_from_main_file](/v1/extensions/img/general_utils_name.webp){ width="2680" height="350" srcset="/v1/extensions/img/general_utils_name-800.webp 800w, /v1/extensions/img/general_utils_name.webp 2680w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
<br/>

![2Ffirst_name_blur_from_main_file](/v1/extensions/img/general_utils_print.webp){ width="1343" height="649" srcset="/v1/extensions/img/general_utils_print-800.webp 800w, /v1/extensions/img/general_utils_print.webp 1343w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
<br/>
<br/>

```typescript
let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{ // field
                label: 'First Name',
                control: T.EDBMasterFormControl.input,
                path: 'name',
                inputTextSettings: {
                    jsCode: [{
                        appendTo: T.EDBMasterInputTextAppendTo.blur,
                        code: `userUtils.GeneralUtils.printTodayInConsole`, // 👈 Call function like this.
                    }],
                }
            }]
        ]
    }
};

```
