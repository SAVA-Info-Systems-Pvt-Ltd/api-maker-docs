---
title: External CSS/JS via CDN
description: How to load external CSS or JavaScript libraries via CDN in UI Maker.
keywords: external, css, via, cdn, UI Maker, deprecated, grid, form, JSON configuration, API Maker
---

# Add External CDN Of JS & CSS

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 You can add external CSS & JS CDN using below method.<br/>
👉 All your code will run after that.<br/>

```typescript
export interface IDBMasterConfig {
    externalLibs: {
        js: [
            // lodash JS CDN
            'https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.21/lodash.min.js',
            
            // moment JS CDN
            'https://cdnjs.cloudflare.com/ajax/libs/moment.js/2.30.1/moment.min.js'
        ],
        css: [
            // animate CSS CDN
            'https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css'
        ]
    };
}
```

### Inbuilt CSS Libraries
[Bootstrap Grid 5.3.3](https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.3/css/bootstrap-grid.min.css)<br/>
[Bootstrap Utilities 5.3.3](https://cdnjs.cloudflare.com/ajax/libs/bootstrap/5.3.3/css/bootstrap-utilities.min.css)


### Inbuilt JS Libraries
👉 Below JS libraries are inbuilt and you can also use them in your custom code.<br/>
👉 You can use their global objects.<br/>

[Papa Parse](https://cdnjs.cloudflare.com/ajax/libs/PapaParse/5.4.1/papaparse.min.js)<br/>
- Global object name : Papa<br/>

[Date-fns Date Utility](https://cdn.jsdelivr.net/npm/date-fns@3.6.0/+esm)<br/>
- Global object name : dateFns<br/>

[Date-fns Timezone Utility](https://cdn.jsdelivr.net/npm/date-fns-tz@3.1.3/+esm)<br/>
- Global object name : dateFnsTz<br/>

![Form Global Objects](/v1/extensions/img/form_global_objects.webp){ width="1440" height="467" srcset="/v1/extensions/img/form_global_objects-800.webp 800w, /v1/extensions/img/form_global_objects.webp 1440w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
