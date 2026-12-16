# Answers and errors

```json
{ "success": true, "statusCode": 200, "data": [], "totalCount": 5, "warnings": [], "logs": [] }

{ "success": false, "statusCode": 400,
  "errors": [ { "type": "required", "field": "name", "message": "…", "code": 400, "dataIndex": 0 } ] }
```

| Key | Holds |
|---|---|
| `data` | the rows, the row, or what a custom API returns |
| `totalCount` | the count before paging, with `getTotalCount=true` |
| `errors` | every problem at once : `type`, `field`, `message`, `code`, `dataIndex` (the row of a list) |

| Status | Means |
|---|---|
| `200`, `201` | done ; created by a save |
| `400` | wrong request : validation, bad query, no body |
| `401` | a token is missing, malformed or expired : get a new one |
| `403` | the token is fine, no group grants the API ; or the origin of the browser is not allowed |
| `404` | no such path ; an unknown id with `throwErrorIfRecordNotFound` |
| `500` | an error of the code or of the database |

| Message | Means |
|---|---|
| `AM_00001` | a field is missing or of the wrong type |
| `AM_00034` | `403` : no group of the API user grants the API |
| `AM_00035` | `401` : `x-am-authorization` is not valid |
| `AM_00092` | the person token is missing |
| `AM_00117` | the row changed since it was read : read it again |

- A custom API may answer another content type (a file, HTML) : its answer is then all its own, without the envelope.
- The response header `x-am-request-id` names the request in the logs of the server : show it with an error.

Docs : https://docs.apimaker.dev/v4/docs/apis-all/response-format.html
