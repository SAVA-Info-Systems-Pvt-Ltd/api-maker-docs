---
title: Format Date in Grid – UI Maker
description: Instructions for applying date formatting within grid views using UI Maker.
keywords: format, date, grid, maker, UI Maker, deprecated, grid, form, JSON configuration, API Maker
---

# Format Date In Grid

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 If you want to convert grid date, you can use "autoFormatDate" property of config.
- It will convert into default format of "dd-MM-yyyy hh:mm:ss a".
- You can also provide optional properties given in below screenshot.
![Convert Grid Date Into This Timezone](/v1/extensions/img/convert_grid_date_into_this_timezone.webp){ width="1714" height="1146" srcset="/v1/extensions/img/convert_grid_date_into_this_timezone-800.webp 800w, /v1/extensions/img/convert_grid_date_into_this_timezone.webp 1714w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }


![Grid Output After Adding DateFormat Property](/v1/extensions/img/grid_output_after_adding_date_format.webp){ width="1626" height="1334" srcset="/v1/extensions/img/grid_output_after_adding_date_format-800.webp 800w, /v1/extensions/img/grid_output_after_adding_date_format.webp 1626w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }


👉 Assign css class as shown below.
![Assign CSS class to grid field](/v1/extensions/img/assign_css_class_to_grid_field.webp){ width="1606" height="484" srcset="/v1/extensions/img/assign_css_class_to_grid_field-800.webp 800w, /v1/extensions/img/assign_css_class_to_grid_field.webp 1606w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
![CSS class assigned to grid field output](/v1/extensions/img/css_class_assigned_to_grid_field_output.webp){ width="1524" height="508" srcset="/v1/extensions/img/css_class_assigned_to_grid_field_output-800.webp 800w, /v1/extensions/img/css_class_assigned_to_grid_field_output.webp 1524w" sizes="(max-width: 76.25em) 100vw, 800px" loading="lazy" }
