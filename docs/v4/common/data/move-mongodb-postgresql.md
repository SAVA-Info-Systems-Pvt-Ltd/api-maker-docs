| MongoDB | PostgreSQL | What to know |
|---|---|---|
| `string` | `text` | **the character U+0000 : refused** |
| `int` | `integer` |  |
| `long` | `bigint` |  |
| `double` | `double precision` |  |
| `decimal` | `numeric` |  |
| `bool` | `boolean` |  |
| `date` | `timestamp(3) with time zone` |  |
| `timestamp` | `bigint` | A value MongoDB makes for its own log : seconds in the upper 32 bits, a counter in the lower. |
| `objectId` | `char(24)` | The 24 letters sort like the ObjectId. bytea is half as long. |
| `binData` | `bytea` | Up to 1 GB. |
| `object`, `array` | `jsonb` | jsonb can have a GIN index. It keeps the last of two equal keys, and not the order of the keys. |
| `regex`, `javascript` | `text` | Only the text : nothing runs it there. |
