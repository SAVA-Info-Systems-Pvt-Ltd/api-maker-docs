---
title: Content Types Example
description: Explore how different response content types like JSON, HTML, XML, YAML, text, and binary work in API Maker with practical examples.
keywords: content, types, example, g.res, code example, API Maker
---

--8<-- "docs/v1/abbr.md"
# *Content Types*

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


> Note: If content type is set and not from above list, then API Maker will consider it as base64 encoded.

--8<-- "docs/v1/examples/res/contentType/HTML.md:body"

--8<-- "docs/v1/examples/res/contentType/JSON.md:body"

--8<-- "docs/v1/examples/res/contentType/OCTET_STREAM.md:body"

--8<-- "docs/v1/examples/res/contentType/TEXT.md:body"

--8<-- "docs/v1/examples/res/contentType/XML.md:body"

--8<-- "docs/v1/examples/res/contentType/YAML.md:body"
