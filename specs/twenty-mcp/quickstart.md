# CONN-TWENTY-MCP — Quickstart

Governing spec: [spec.md](spec.md).

1. Check that every tool serves the effect of its code (CONN-TWENTY-MCP-R005): `uv run pytest tests/test_tool_effects.py`.
2. Check that a GraphQL read needs no approval and a mutation is refused (CONN-TWENTY-MCP-R006): `uv run pytest tests/test_graphql_read_only.py`.
3. Run the whole suite: `uv run pytest tests`.
