---
keywords: UI Maker, deprecated extension, grid, form, JSON configuration, API Maker
---

# Rating Form Control (v1.12+)

!!! deprecated "UI Maker is deprecated"
    UI Maker is kept for the projects which use it and will be removed in API Maker v4. New admin screens are better built with any frontend framework on top of the [generated APIs](/v1/docs/apis-all/overview.html).

## Show basic rating

```typescript

let dbMasterConfig: T.IDBMasterConfig = {
    form: {
        fields: [
            [{
                label: 'Ratings',
                control: T.EDBMasterFormControl.rating,
                path: 'rating_field',

                ratingSettings: {
                    stars: 10,
                    
                    //     cancelIconHTML: `<img 
                    // src="https://primefaces.org/cdn/primeng/images/demo/rating/cancel.png" 
                    // width="25px" 
                    // height="25px" />`,

                    //     onIconHTML: `<img 
                    // src="https://primefaces.org/cdn/primeng/images/demo/rating/custom-icon-active.png" 
                    // width="25px" 
                    // height="25px" />`,


                    //     offIconHTML: `<img 
                    // src="https://primefaces.org/cdn/primeng/images/demo/rating/custom-icon.png"
                    // width="25px"
                    // height="25px" />`,
                }
            }],
        ]
    }
};

```

## Interface Documentation

```typescript
ratingSettings_generated
```
