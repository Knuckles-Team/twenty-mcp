# Twenty

[Pages](https://knuckles-team.github.io/twenty-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=twenty-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/twenty-mcp)](https://pypi.org/project/twenty-mcp/) [![License](https://img.shields.io/pypi/l/twenty-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/twenty-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/twenty-mcp/actions/workflows/connector.yml)

Look up and change the companies, people, opportunities and custom objects in your Twenty CRM.

## What you can ask

- Which opportunities are open for Acme, and who is the main contact?
- Create a person called Ada Lovelace at the company Analytical Engines.
- Find duplicate companies in the CRM and list them.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Twenty tools")`. Arbora serves this connector as the fleet server `twenty-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `twenty-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install twenty-mcp
TWENTY_URL=https://crm.example.com TWENTY_TOKEN=your-api-key twenty-mcp --transport stdio
```

## Example

Returns a page of contacts from the CRM; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "twenty-mcp",
        "tool": "twenty_get_people",
        "arguments": {},
    },
)
```

## Tools by purpose

53 tools; 19 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Companies | List, read, create, update and delete companies. | `twenty_create_company`, `twenty_delete_company`, `twenty_update_company` |
| People | List, read, create, update and delete contacts. | `twenty_create_person`, `twenty_delete_person`, `twenty_update_person` |
| Opportunities | List, read, create, update and delete opportunities. | `twenty_create_opportunity`, `twenty_delete_opportunity`, `twenty_update_opportunity` |
| Any object | Search, read, create, update and delete records of any built-in or custom object, find duplicates, or change up to 60 at once. | `twenty_batch_create_records`, `twenty_batch_delete_records`, `twenty_batch_update_records`, `twenty_create_record`, `twenty_delete_record`, `twenty_find_duplicates`, `twenty_update_record` |
| Schema | Read the workspace's objects, fields and relations, or create, update and delete custom ones. | `twenty_create_metadata_field`, `twenty_create_metadata_object`, `twenty_create_metadata_relation`, `twenty_delete_metadata_field`, `twenty_delete_metadata_object`, `twenty_delete_metadata_relation`, `twenty_request_metadata`, `twenty_update_metadata_field`, `twenty_update_metadata_object`, `twenty_update_metadata_relation` |
| GraphQL | Run your own GraphQL queries and mutations. | `twenty_execute_gql`, `twenty_graphql` |
| Access and webhooks | Manage OAuth clients and tokens, create an API key and check webhook signatures. | `twenty_client_credentials_oauth_token`, `twenty_exchange_oauth_token`, `twenty_provision_api_key`, `twenty_refresh_oauth_token`, `twenty_register_oauth_client` |
| Knowledge graph | Load the records of a CRM object into the knowledge graph. | `twenty_ingest_records` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `TWENTY_URL` | yes | Base address of your Twenty server (TWENTY_MCP_BASE_URL is read as a fallback). |
| `TWENTY_TOKEN` | yes | API key of a Twenty workspace. |
| `TWENTY_MCP_USERNAME` | no | Account e-mail used to sign in when no API key is set. |
| `TWENTY_MCP_PASSWORD` | no | Password of that account. |
| `TWENTY_API_PREFIX` | no | Path prefix of the REST API if your server is not at the root. |
| `TWENTY_TLS_PROFILE` | no | Name of the TLS profile used to verify the server certificate. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
