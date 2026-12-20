---
title: UI Maker Getting Started Guide
description: Quick setup guide for using UI Maker to build forms and UIs in API Maker.
keywords: maker, getting, started, guide, UI Maker, deprecated, grid, form, JSON configuration, API Maker
---

# How it looks

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 When you install API Maker + Extensions, you will see this icon available in API Maker dashboard.<br/>

![API Maker Dashboard with UI Maker](/v1/extensions/img/am_dashboard_ui_maker.webp){ width="2560" height="2562" srcset="/v1/extensions/img/am_dashboard_ui_maker-800.webp 800w, /v1/extensions/img/am_dashboard_ui_maker.webp 2560w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }

👉 On click of that you will see empty list of UI Pages.<br/>
👉 Add new UI Page by clicking on top right corner.<br/>

![Add Form 1](/v1/extensions/img/students_form_1.webp){ width="1952" height="632" srcset="/v1/extensions/img/students_form_1-800.webp 800w, /v1/extensions/img/students_form_1.webp 1952w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
![Add Form Config](/v1/extensions/img/Students_form_config_1.webp){ width="1952" height="822" srcset="/v1/extensions/img/Students_form_config_1-800.webp 800w, /v1/extensions/img/Students_form_config_1.webp 1952w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }


👉 Below is students table schema
![Students Table Schema](/v1/extensions/img/Students_table_schema.webp){ width="1600" height="972" srcset="/v1/extensions/img/Students_table_schema-800.webp 800w, /v1/extensions/img/Students_table_schema.webp 1600w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }


👉 Your basic UI Page is ready. To view this UI Page, you can click on blue icon as shown in below image of grid.
![UI Pages Grid](/v1/extensions/img/Students_one_column_grid.webp){ width="2136" height="198" srcset="/v1/extensions/img/Students_one_column_grid-800.webp 800w, /v1/extensions/img/Students_one_column_grid.webp 2136w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }

👉 URL will look like below & you need to pass tokens as per your authorization settings.
```text
http://____host_port____/?admin-path=admin&db-master-name=Students&x-am-authorization=____token____
```

👉 Simple UI page will look like below.
![Simple UI Page One Column View](/v1/extensions/img/Students_list_view_1.webp){ width="2152" height="956" srcset="/v1/extensions/img/Students_list_view_1-800.webp 800w, /v1/extensions/img/Students_list_view_1.webp 2152w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
