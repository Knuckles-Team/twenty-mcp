# Twenty CRM

Connects Twenty CRM so you can look up companies and people, create opportunities, update records, and find duplicates.

**Ask your agent**

- Which companies did we contact this month?
- Show the open opportunities for the north region.
- Update the phone number for this contact.

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Twenty CRM tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install twenty-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `twenty_create_company`, `twenty_update_company`, `twenty_delete_company`, `twenty_create_person`.

## Overview

`twenty-mcp` wraps the [Twenty CRM](https://twenty.com/) REST and GraphQL surface with
typed, deterministic MCP tools, and ships a Pydantic-AI agent that delegates CRM work
to those tools. It provides:

- **`Api`** — a multi-inheritance client facade (`CrmApi` + `MetadataApi` + `OauthApi`)
  over the Twenty REST/GraphQL API, built on a tolerant `requests` session.
- **Action-dispatch MCP tools** — `twenty_mcp_crm`, `twenty_mcp_metadata`, and
  `twenty_mcp_oauth`, each routing a named action onto the corresponding client method,
  with per-domain registration switches (`CRMTOOL`, `METADATATOOL`, `OAUTHTOOL`).
- **A Pydantic-AI agent** (`twenty-agent` console script) that connects to the MCP
  server over `MCP_URL` and exposes an HTTP API and optional web UI.

The server remains inactive against the CRM when credentials are absent — every
configuration value is read from the environment.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose, Caddy + Technitium.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `Api` client, and example prompts.
- :material-database-cog: **[Backing Platform](platform.md)** — deploy Twenty CRM with Docker.
- :material-tag-multiple: **[Overview](overview.md)** — the dynamic facade architecture.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:TWENTY-*` registry.
- :material-chart-timeline-variant: **[Spec delivery](spec-delivery/)** — generated requirements, status, and evidence from the canonical Pages dashboard.

</div>

## Quick start

```bash
pip install "twenty-mcp[mcp]"
twenty-mcp                       # stdio MCP server (default transport)
```

Connect it to a Twenty CRM instance:

```bash
export TWENTY_URL=http://your-twenty:3000
export TWENTY_TOKEN=your_developer_access_token
twenty-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, the agent server, reverse
proxy, DNS).
