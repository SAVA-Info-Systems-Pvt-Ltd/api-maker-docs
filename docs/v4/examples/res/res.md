---
title: The Answer in Code (g.res)
description: Shape the answer of an API in your code with g.res of API Maker - output, status code, errors, warnings and content type (JSON, HTML, text, XML, YAML, bytes).
keywords: g.res, response, output, status code, errors, warnings, shared, content type, HTML, XML, YAML, octet stream, code example, API Maker
---

# The answer : g.res

Custom APIs and hooks shape the answer of the request through `g.res`.

## Output { #output }

=== "TypeScript"

    ```typescript linenums="1"
    g.res.output = { hello: 'world' };
    ```

=== "Python"

    ```python linenums="1"
    g.res.output = {'hello': 'world'}
    ```

=== "PHP"

    ```php linenums="1"
    $g->res->output = ['hello' => 'world'];
    ```

=== "C#"

    ```csharp linenums="1"
    g.Res.Output = new JsonObject { ["hello"] = "world" };
    ```

=== "Go"

    ```go linenums="1"
    g.Res.SetOutput(am.M{"hello": "world"})
    ```

=== "Rust"

    ```rust linenums="1"
    g.res.set_output(json!({ "hello": "world" }));
    ```

=== "Java"

    ```java linenums="1"
    g.res.setOutput(Map.of("hello", "world"));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.res.output = mapOf("hello" to "world")
    ```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": {
        "hello": "world"
    }
}
```

## Status code { #status-code }

`statusCode` use to set/get status code of the response.

=== "TypeScript"

    ```typescript linenums="1"
    g.res.statusCode = T.EStatusCode.BAD_REQUEST;
    ```

=== "Python"

    ```python linenums="1"
    g.res.status_code = 400  # BAD_REQUEST
    ```

=== "PHP"

    ```php linenums="1"
    $g->res->statusCode = 400; // BAD_REQUEST
    ```

=== "C#"

    ```csharp linenums="1"
    g.Res.StatusCode = 400; // BAD_REQUEST
    ```

=== "Go"

    ```go linenums="1"
    g.Res.SetStatusCode(400) // BAD_REQUEST
    ```

=== "Rust"

    ```rust linenums="1"
    g.res.set_status_code(400); // BAD_REQUEST
    ```

=== "Java"

    ```java linenums="1"
    g.res.setStatusCode(400); // BAD_REQUEST
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.res.statusCode = 400 // BAD_REQUEST
    ```

Response
```json
{
    "success": false,
    "statusCode": 400,
    "data": 400
}
```

All supported status code.
```text
OK = 200,
NO_CONTENT = 204,
CREATED = 201,
BAD_REQUEST = 400,
UNAUTHORIZED = 401,
FORBIDDEN = 403,
RESOURCE_NOT_FOUND = 404,
INTERNAL_SERVER_ERROR = 500
```

## Errors { #errors }

=== "TypeScript"

    ```typescript linenums="1"
    g.res.errors = [{ code: 400, message: "Error message here." }];
    ```

=== "Python"

    ```python linenums="1"
    g.res.errors = [{'code': 400, 'message': 'Error message here.'}]
    ```

=== "PHP"

    ```php linenums="1"
    $g->res->errors = [['code' => 400, 'message' => 'Error message here.']];
    ```

=== "C#"

    ```csharp linenums="1"
    g.Res["errors"] = new JsonArray(new JsonObject { ["code"] = 400, ["message"] = "Error message here." });
    ```

=== "Go"

    ```go linenums="1"
    g.Res.M["errors"] = []any{am.M{"code": 400, "message": "Error message here."}}
    ```

=== "Rust"

    ```rust linenums="1"
    *g.res.errors_mut() = json!([{ "code": 400, "message": "Error message here." }]);
    ```

=== "Java"

    ```java linenums="1"
    g.res.setErrors(List.of(new ResponseError(Map.of("code", 400, "message", "Error message here."))));
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.res.errors = listOf(ResponseError(mapOf("code" to 400, "message" to "Error message here.")))
    ```

Response
```json
{
    "success": false,
    "statusCode": 400,
    "errors": [
        {
            "code": 400,
            "message": "Error message here."
        }
    ],
    "warnings": []
}
```

## Warnings { #warnings }

=== "TypeScript"

    ```typescript linenums="1"
    g.res.warnings = [{ code: 401, message: "This is warning!" }];
    return { hello: 'v2' };
    ```

=== "Python"

    ```python linenums="1"
    g.res.warnings = [{'code': 401, 'message': 'This is warning!'}]
    return {'hello': 'v2'}
    ```

=== "PHP"

    ```php linenums="1"
    $g->res->warnings = [['code' => 401, 'message' => 'This is warning!']];
    return ['hello' => 'v2'];
    ```

=== "C#"

    ```csharp linenums="1"
    g.Res["warnings"] = new JsonArray(new JsonObject { ["code"] = 401, ["message"] = "This is warning!" });
    return new { hello = "v2" };
    ```

=== "Go"

    ```go linenums="1"
    g.Res.M["warnings"] = []any{am.M{"code": 401, "message": "This is warning!"}}
    return am.M{"hello": "v2"}, nil
    ```

=== "Rust"

    ```rust linenums="1"
    *g.res.warnings_mut() = json!([{ "code": 401, "message": "This is warning!" }]);
    Ok(json!({ "hello": "v2" }))
    ```

=== "Java"

    ```java linenums="1"
    g.res.setWarnings(List.of(new ResponseError(Map.of("code", 401, "message", "This is warning!"))));
    return Map.of("hello", "v2");
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.res.warnings = listOf(ResponseError(mapOf("code" to 401, "message" to "This is warning!")))
    return mapOf("hello" to "v2")
    ```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": {
        "hello": "v2"
    },
    "warnings": [
        {
            "code": 401,
            "message": "This is warning!"
        }
    ]
}
```

## Shared between hooks and code { #shared }

`g.res.shared` is used to share data between post-hooks, pre-hooks, and code within that API.

=== "TypeScript"

    ```typescript linenums="1"
    g.res.shared.name = 'Joe';
    return g.res.shared.name;
    ```

=== "Python"

    ```python linenums="1"
    g.res.shared.name = 'Joe'
    return g.res.shared.name
    ```

=== "PHP"

    ```php linenums="1"
    $g->res->shared->name = 'Joe';
    return $g->res->shared->name;
    ```

=== "C#"

    ```csharp linenums="1"
    g.Res.Shared["name"] = "Joe";
    return g.Res.Shared.GetString("name");
    ```

=== "Go"

    ```go linenums="1"
    g.Res.Shared()["name"] = "Joe"
    return g.Res.Shared().String("name"), nil
    ```

=== "Rust"

    ```rust linenums="1"
    g.res.shared_mut()["name"] = json!("Joe");
    Ok(g.res.shared()["name"].clone())
    ```

=== "Java"

    ```java linenums="1"
    g.res.getShared().put("name", "Joe");
    return g.res.getShared().getString("name");
    ```

=== "Kotlin"

    ```kotlin linenums="1"
    g.res.shared["name"] = "Joe"
    return g.res.shared.getString("name")
    ```

Response
```json
{
    "success": true,
    "statusCode": 200,
    "data": "Joe"
}
```

## Content types { #content-types }

- The user does not need to set the response content type to send JSON as a response.
- If the response content type is not set that means it is application/JSON.

If ContentType is set to below system will return data accordingly.
```text
JSON = 'application/json'
XML = 'text/xml'
YAML = 'text/yaml'
TEXT = 'text/plain'
HTML = 'text/html'
```


> Note: If content type is set and not from above list, then API Maker will consider a text the code returns as base64 encoded. Bytes the code returns (a `Buffer`, `bytes`, `byte[]`, `[]byte`…) are sent as they are, whatever the content type : see OCTET_STREAM below.

### HTML { #html }

=== "TypeScript"

    ```typescript title="Content type HTML" linenums="1"
    g.res.contentType = T.EContentType.HTML;
    return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>";
    ```

=== "Python"

    ```python title="Content type HTML" linenums="1"
    g.res.content_type = 'text/html'
    return '<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>'
    ```

=== "PHP"

    ```php title="Content type HTML" linenums="1"
    $g->res->contentType = 'text/html';
    return '<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>';
    ```

=== "C#"

    ```csharp title="Content type HTML" linenums="1"
    g.Res.ContentType = "text/html";
    return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>";
    ```

=== "Go"

    ```go title="Content type HTML" linenums="1"
    g.Res.SetContentType("text/html")
    return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>", nil
    ```

=== "Rust"

    ```rust title="Content type HTML" linenums="1"
    g.res.set_content_type("text/html");
    Ok(json!("<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>"))
    ```

=== "Java"

    ```java title="Content type HTML" linenums="1"
    g.res.setContentType("text/html");
    return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>";
    ```

=== "Kotlin"

    ```kotlin title="Content type HTML" linenums="1"
    g.res.contentType = "text/html"
    return "<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>"
    ```

Response
```html
<!DOCTYPE html><html><body><h1>My First Heading </h1><p> My first paragraph.</p></body></html>
```

### JSON { #json }

=== "TypeScript"

    ```typescript title="Content type JSON" linenums="1"
    g.res.contentType = T.EContentType.JSON;
    g.res.errors = [{ code: 401, message: "This is error" }];
    g.res.statusCode = 555;
    return "World";
    ```

=== "Python"

    ```python title="Content type JSON" linenums="1"
    g.res.content_type = 'application/json'
    g.res.errors = [{'code': 401, 'message': 'This is error'}]
    g.res.status_code = 555
    return 'World'
    ```

=== "PHP"

    ```php title="Content type JSON" linenums="1"
    $g->res->contentType = 'application/json';
    $g->res->errors = [['code' => 401, 'message' => 'This is error']];
    $g->res->statusCode = 555;
    return 'World';
    ```

=== "C#"

    ```csharp title="Content type JSON" linenums="1"
    g.Res.ContentType = "application/json";
    g.Res["errors"] = new JsonArray(new JsonObject { ["code"] = 401, ["message"] = "This is error" });
    g.Res.StatusCode = 555;
    return "World";
    ```

=== "Go"

    ```go title="Content type JSON" linenums="1"
    g.Res.SetContentType("application/json")
    g.Res.M["errors"] = []any{am.M{"code": 401, "message": "This is error"}}
    g.Res.SetStatusCode(555)
    return "World", nil
    ```

=== "Rust"

    ```rust title="Content type JSON" linenums="1"
    g.res.set_content_type("application/json");
    *g.res.errors_mut() = json!([{ "code": 401, "message": "This is error" }]);
    g.res.set_status_code(555);
    Ok(json!("World"))
    ```

=== "Java"

    ```java title="Content type JSON" linenums="1"
    g.res.setContentType("application/json");
    g.res.setErrors(List.of(new ResponseError(Map.of("code", 401, "message", "This is error"))));
    g.res.setStatusCode(555);
    return "World";
    ```

=== "Kotlin"

    ```kotlin title="Content type JSON" linenums="1"
    g.res.contentType = "application/json"
    g.res.errors = listOf(ResponseError(mapOf("code" to 401, "message" to "This is error")))
    g.res.statusCode = 555
    return "World"
    ```

Response
```json
{
    "success": false,
    "statusCode": 555,
    "data": "World",
    "errors": [
        {
            "code": 401,
            "message": "This is error"
        }
    ],
    "warnings": []
}
```

### Bytes : application/octet-stream { #octet-stream }

=== "TypeScript"

    ```typescript title="Content type OCTET_STREAM" linenums="1"
    g.res.contentType = T.EContentType.OCTET_STREAM;
    ```

=== "Python"

    ```python title="Content type OCTET_STREAM" linenums="1"
    g.res.content_type = 'application/octet-stream'
    ```

=== "PHP"

    ```php title="Content type OCTET_STREAM" linenums="1"
    $g->res->contentType = 'application/octet-stream';
    ```

=== "C#"

    ```csharp title="Content type OCTET_STREAM" linenums="1"
    g.Res.ContentType = "application/octet-stream";
    ```

=== "Go"

    ```go title="Content type OCTET_STREAM" linenums="1"
    g.Res.SetContentType("application/octet-stream")
    ```

=== "Rust"

    ```rust title="Content type OCTET_STREAM" linenums="1"
    g.res.set_content_type("application/octet-stream");
    ```

=== "Java"

    ```java title="Content type OCTET_STREAM" linenums="1"
    g.res.setContentType("application/octet-stream");
    ```

=== "Kotlin"

    ```kotlin title="Content type OCTET_STREAM" linenums="1"
    g.res.contentType = "application/octet-stream"
    ```

- It will download the image.

=== "TypeScript"

    ```typescript title="base64" linenums="1"
    g.res.contentType = 'image/gif' as T.EContentType;
    return 'data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=';
    ```

=== "Python"

    ```python title="base64" linenums="1"
    g.res.content_type = 'image/gif'
    return 'data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA='
    ```

=== "PHP"

    ```php title="base64" linenums="1"
    $g->res->contentType = 'image/gif';
    return 'data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=';
    ```

=== "C#"

    ```csharp title="base64" linenums="1"
    g.Res.ContentType = "image/gif";
    return "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=";
    ```

=== "Go"

    ```go title="base64" linenums="1"
    g.Res.SetContentType("image/gif")
    return "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=", nil
    ```

=== "Rust"

    ```rust title="base64" linenums="1"
    g.res.set_content_type("image/gif");
    Ok(json!("data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA="))
    ```

=== "Java"

    ```java title="base64" linenums="1"
    g.res.setContentType("image/gif");
    return "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=";
    ```

=== "Kotlin"

    ```kotlin title="base64" linenums="1"
    g.res.contentType = "image/gif"
    return "data:image/gif;base64,R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA="
    ```

- It will send the bytes as they are : a file the code read or downloaded, a PDF it made. Return the bytes (a `Buffer`, `bytes`, `byte[]`, `[]byte`), or leave them in `g.res.output` : the answer is those bytes, under the content type the code names, whatever it is (`image/png`, `application/pdf`…). Headers of the code go with them (`Content-Disposition`, `Cache-Control`).

=== "TypeScript"

    ```typescript title="bytes" linenums="1"
    const picture = Buffer.from('R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=', 'base64');
    g.res.contentType = 'image/gif' as T.EContentType;
    g.res.headers = { 'Content-Disposition': 'inline; filename="pixel.gif"' };
    return picture;
    ```

=== "Python"

    ```python title="bytes" linenums="1"
    import base64

    picture = base64.b64decode('R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=')
    g.res.content_type = 'image/gif'
    g.res.headers = {'Content-Disposition': 'inline; filename="pixel.gif"'}
    return picture
    ```

=== "PHP"

    ```php title="bytes" linenums="1"
    // A text of PHP holds bytes too : AmBytes says that these are bytes.
    $picture = base64_decode('R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=');
    $g->res->contentType = 'image/gif';
    $g->res->headers = ['Content-Disposition' => 'inline; filename="pixel.gif"'];
    return new AmBytes($picture);
    ```

=== "C#"

    ```csharp title="bytes" linenums="1"
    var picture = Convert.FromBase64String("R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=");
    g.Res.ContentType = "image/gif";
    g.Res.Headers = new JsonObject { ["Content-Disposition"] = "inline; filename=\"pixel.gif\"" };
    return picture;
    ```

=== "Go"

    ```go title="bytes" linenums="1"
    import "encoding/base64"

    picture, err := base64.StdEncoding.DecodeString("R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=")
    if err != nil {
    	return nil, err
    }
    g.Res.SetContentType("image/gif")
    g.Res.SetHeaders(am.M{"Content-Disposition": `inline; filename="pixel.gif"`})
    return picture, nil
    ```

=== "Rust"

    ```rust title="bytes" linenums="1"
    // The bytes of the picture, as they are : a value of JSON has nothing which stands for bytes, `am::bytes` does.
    let picture = b"GIF89a\x01\0\x01\0\x80\0\0\xff\xff\xff\xff\xff\xff!\xf9\x04\x01\n\0\x01\0,\0\0\0\0\x01\0\x01\0\0\x02\x02L\x01\0;\0";
    g.res.set_content_type("image/gif");
    g.res.set_headers(json!({ "Content-Disposition": "inline; filename=\"pixel.gif\"" }));
    Ok(am::bytes(picture))
    ```

=== "Java"

    ```java title="bytes" linenums="1"
    byte[] picture = Base64.getDecoder().decode("R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=");
    g.res.setContentType("image/gif");
    g.res.setHeaders(Map.of("Content-Disposition", "inline; filename=\"pixel.gif\""));
    return picture;
    ```

=== "Kotlin"

    ```kotlin title="bytes" linenums="1"
    val picture = java.util.Base64.getDecoder().decode("R0lGODlhAQABAIAAAP///////yH5BAEKAAEALAAAAAABAAEAAAICTAEAOwA=")
    g.res.contentType = "image/gif"
    g.res.setHeaders(mapOf("Content-Disposition" to "inline; filename=\"pixel.gif\""))
    return picture
    ```

### Text { #text }

=== "TypeScript"

    ```typescript title="Content type TEXT" linenums="1"
    g.res.contentType = T.EContentType.TEXT;
    return "Hello world from the API Maker.";
    ```

=== "Python"

    ```python title="Content type TEXT" linenums="1"
    g.res.content_type = 'text/plain'
    return 'Hello world from the API Maker.'
    ```

=== "PHP"

    ```php title="Content type TEXT" linenums="1"
    $g->res->contentType = 'text/plain';
    return 'Hello world from the API Maker.';
    ```

=== "C#"

    ```csharp title="Content type TEXT" linenums="1"
    g.Res.ContentType = "text/plain";
    return "Hello world from the API Maker.";
    ```

=== "Go"

    ```go title="Content type TEXT" linenums="1"
    g.Res.SetContentType("text/plain")
    return "Hello world from the API Maker.", nil
    ```

=== "Rust"

    ```rust title="Content type TEXT" linenums="1"
    g.res.set_content_type("text/plain");
    Ok(json!("Hello world from the API Maker."))
    ```

=== "Java"

    ```java title="Content type TEXT" linenums="1"
    g.res.setContentType("text/plain");
    return "Hello world from the API Maker.";
    ```

=== "Kotlin"

    ```kotlin title="Content type TEXT" linenums="1"
    g.res.contentType = "text/plain"
    return "Hello world from the API Maker."
    ```

Response
```text
Hello world from the API Maker.
```

### XML { #xml }

=== "TypeScript"

    ```typescript title="Content type XML" linenums="1"
    g.res.contentType = T.EContentType.XML;
    return "Hello world from the API Maker.";
    ```

=== "Python"

    ```python title="Content type XML" linenums="1"
    g.res.content_type = 'text/xml'
    return 'Hello world from the API Maker.'
    ```

=== "PHP"

    ```php title="Content type XML" linenums="1"
    $g->res->contentType = 'text/xml';
    return 'Hello world from the API Maker.';
    ```

=== "C#"

    ```csharp title="Content type XML" linenums="1"
    g.Res.ContentType = "text/xml";
    return "Hello world from the API Maker.";
    ```

=== "Go"

    ```go title="Content type XML" linenums="1"
    g.Res.SetContentType("text/xml")
    return "Hello world from the API Maker.", nil
    ```

=== "Rust"

    ```rust title="Content type XML" linenums="1"
    g.res.set_content_type("text/xml");
    Ok(json!("Hello world from the API Maker."))
    ```

=== "Java"

    ```java title="Content type XML" linenums="1"
    g.res.setContentType("text/xml");
    return "Hello world from the API Maker.";
    ```

=== "Kotlin"

    ```kotlin title="Content type XML" linenums="1"
    g.res.contentType = "text/xml"
    return "Hello world from the API Maker."
    ```

Response
```xml
<?xml version='1.0'?>
<root>
    <success>true</success>
    <statusCode>200</statusCode>
    <data>Hello world from the API Maker.</data>
</root>
```

### YAML { #yaml }

=== "TypeScript"

    ```typescript title="Content type YAML" linenums="1"
    g.res.contentType = T.EContentType.YAML;
    return "Hello world from the API Maker.";
    ```

=== "Python"

    ```python title="Content type YAML" linenums="1"
    g.res.content_type = 'text/yaml'
    return 'Hello world from the API Maker.'
    ```

=== "PHP"

    ```php title="Content type YAML" linenums="1"
    $g->res->contentType = 'text/yaml';
    return 'Hello world from the API Maker.';
    ```

=== "C#"

    ```csharp title="Content type YAML" linenums="1"
    g.Res.ContentType = "text/yaml";
    return "Hello world from the API Maker.";
    ```

=== "Go"

    ```go title="Content type YAML" linenums="1"
    g.Res.SetContentType("text/yaml")
    return "Hello world from the API Maker.", nil
    ```

=== "Rust"

    ```rust title="Content type YAML" linenums="1"
    g.res.set_content_type("text/yaml");
    Ok(json!("Hello world from the API Maker."))
    ```

=== "Java"

    ```java title="Content type YAML" linenums="1"
    g.res.setContentType("text/yaml");
    return "Hello world from the API Maker.";
    ```

=== "Kotlin"

    ```kotlin title="Content type YAML" linenums="1"
    g.res.contentType = "text/yaml"
    return "Hello world from the API Maker."
    ```

Response
```yaml
success: true
statusCode: 200
data: Hello world from the API Maker.
```

## Related

- [The global object g](/v4/docs/pre-defined-terms/global-object-g.html) · [Response format](/v4/docs/apis-all/response-format.html) · [The request : g.req](/v4/examples/req/req.html)
