# CONN-TWENTY-MCP — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-TWENTY-MCP-R001` | `tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing` | `tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing` shows two endpoints, Origin on both, and token-only Authorization. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-TWENTY-MCP-R002`: `tests/test_scion_sdk_line.py::test_the_scion_sdk_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-TWENTY-MCP-R003`: `tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key` — serves recorded records through the real sync runner and asserts the key node and the edge match the contract key for each spelling; `test_an_unusable_key_refuses_one_edge_and_not_the_run` asserts one per-edge refusal with a completed run.
- `CONN-TWENTY-MCP-R005`: `tests/test_tool_effects.py::test_every_tool_serves_the_effect_of_its_code` lists the built server against three written tables; `test_only_the_destructive_tools_are_declared_destructive` reads the declaration of each tool; `test_the_effects_the_verb_rule_misjudges_are_declared` pins the `EFFECTS` table; `test_a_write_without_approval_or_confirmation_sends_nothing` counts the requests sent without an approval, without a confirmation and with both; `test_the_graph_ingest_runs_without_an_approval` calls the ingest without an approval and asserts one read request; `test_the_discovery_reply_is_a_closed_model` calls the tool with a reply that holds an extra key and asserts that the key is not served.
- `CONN-TWENTY-MCP-R006`: `tests/test_graphql_read_only.py::test_a_document_with_a_mutation_or_subscription_sends_nothing` counts the requests for a mutation, a subscription, two operations and a mutation behind an operation name; `test_a_query_runs_without_an_approval` sends queries that hold the word mutation in a comment, a string and a name; `test_a_document_that_does_not_parse_sends_nothing` and `test_the_mutation_tool_names_the_operation` cover the other two paths.
- `CONN-TWENTY-MCP-R007`: `tests/test_wheel_packages.py::test_the_package_search_finds_only_the_connector` applies the include patterns to the top-level folders and finds `twenty_mcp` and no other.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-TWENTY-MCP-R002` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-TWENTY-MCP-R002` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-TWENTY-MCP-R003` | `CONN-TWENTY-MCP-R003` (a value that is no key refuses one edge) | n/a: the key is a pure function of the record value and the contract, so it needs no other service | n/a: each record is read and mapped on its own | `CONN-TWENTY-MCP-R003` (a refused edge leaves the record and its other edges in the batch) | n/a: the key node id is a pure function of the contract and the key, so a replay lands the same node | n/a: the sync budget of the SDK bounds the run | n/a: the row reads records with the existing credential | n/a: the edge is added in the same release as the SDK 0.17 move |
| `CONN-TWENTY-MCP-R005` | `CONN-TWENTY-MCP-R005` (a discovery reply without an issuer is an error, not an empty model) | n/a: the declarations ship in this package and the pinned SDK | n/a: the effects are set once, before the server serves | n/a: a refused write sends no request | n/a: listing the tools changes nothing | n/a: the pass runs in process | `CONN-TWENTY-MCP-R005` (a write without an approval or a confirmation is refused and sends no request) | `CONN-TWENTY-MCP-R005` (a client that called a write without an approval must now get one) |
| `CONN-TWENTY-MCP-R006` | `CONN-TWENTY-MCP-R006` (a document that does not parse sends no request) | n/a: the parser comes with the `graphql` extra of the pinned SDK | n/a: the check reads one document | `CONN-TWENTY-MCP-R006` (a mixed document is refused whole, so no part of it runs) | n/a: a refused document sends no request | n/a: the check runs in process | `CONN-TWENTY-MCP-R006` (a mutation without an approval has no path through the read tool) | `CONN-TWENTY-MCP-R006` (a client that sent a mutation to `twenty_graphql` must use `twenty_execute_gql`) |
| `CONN-TWENTY-MCP-R007` | n/a: the row reads one manifest entry | n/a: the build backend is fixed by pyproject.toml | n/a: one build reads one tree | n/a: a wheel is built whole or not at all | n/a: a second build finds the same packages | n/a: the search reads local folders | n/a: the row holds no credential | n/a: the import package keeps its name and its files |
