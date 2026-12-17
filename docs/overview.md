# Technical Overview — Twenty MCP

This package provides native integration with Twenty MCP services for Pydantic AI agents.

## Architecture
Integrates a high-performance REST client with FastMCP to expose clean tool tags under the `TWENTY` prefix.

`Api` is a multi-inheritance facade over the CRM, metadata and OAuth clients (`CrmApi`, `MetadataApi`, `OauthApi`), each built on a shared `ApiClientBase` that carries the HTTP request handling. Credentials come from the auth handler in `auth.py`.

```mermaid
graph TD
    User([Agent]) --> Server[FastMCP server]
    Server --> Facade[Api facade]
    Facade --> ClientBase[ApiClientBase]
    Facade --> Auth[Credential auth handler]
    ClientBase --> Service([Twenty API])
```
