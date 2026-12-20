---
title: UI Maker Export to CSV
description: How to enable exporting UI data as CSV files via UI Maker.
keywords: maker, export, csv, UI Maker, deprecated, grid, form, JSON configuration, API Maker
---

# Export In CSV

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

👉 To enable support for CSV export, just add below config.<br/>

```typescript
export interface IDBMasterConfig {
    operations: {
        exportData: {
            showExportButton: true,
            csv: {
                enable: true,
                // labelCSV: 'Export',
                // labelCSVSelected: 'Export Selected',
            }
        },
    }
}
```
