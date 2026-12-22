# CONN-TWENTY-MCP — Quickstart

Governing spec: [spec.md](spec.md).

1. Check that every tool serves the effect of its code (CONN-TWENTY-MCP-R005): `uv run pytest tests/test_tool_effects.py`.
2. Check that a GraphQL read needs no approval and a mutation is refused (CONN-TWENTY-MCP-R006): `uv run pytest tests/test_graphql_read_only.py`.
3. Run the whole suite: `uv run pytest tests`.

## Scenario

The connector imports prospects with their source, keeps consent and suppression, prepares segments and drafts, and hands over won work. It sends no message.

## The customer system holds prospects, consent and campaigns

The planned tests of `CONN-TWENTY-MCP-R004` run with recorded answers:

```sh
uv run pytest tests/test_outreach.py
```
