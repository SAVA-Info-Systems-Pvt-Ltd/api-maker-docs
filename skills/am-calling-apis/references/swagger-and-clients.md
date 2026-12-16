# Swagger and generated clients

- Each API user can have its Swagger docs : open the API user in the admin panel, enable Swagger docs and generate a
  Swagger Token. **View Swagger JSON** opens its URL.
- The document lists only the APIs that API user can call : its database, custom and system APIs.
- The URL answers an OpenAPI 3.0 document : give it to any tool which reads OpenAPI, such as a generator of clients.
- An API which asks for several tokens says so in the document : a call carries all of them. An API which takes files
  gets a form with its fields of files.
- The URL answers only while Swagger docs are enabled for that API user. Disable them, or generate a new token, to stop
  an old URL from working.

## Rules

- Generate the client from the document of the API user the app runs as : it then holds only what the app may call.
- Generate it again after the APIs change ; do not edit the generated code by hand.

Docs : https://docs.apimaker.dev/v4/docs/features/developer-tools.html
