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

- `CONN-TWENTY-MCP-R002`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-TWENTY-MCP-R003`: `tests/test_commitment_link_edge.py::test_the_emitted_key_is_the_contracts_own_key` — serves recorded records through the real sync runner and asserts the key node and the edge match the contract key for each spelling; `test_an_unusable_key_refuses_one_edge_and_not_the_run` asserts one per-edge refusal with a completed run.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-TWENTY-MCP-R002` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-TWENTY-MCP-R002` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-TWENTY-MCP-R003` | `CONN-TWENTY-MCP-R003` (a value that is no key refuses one edge) | n/a: the key is a pure function of the record value and the contract, so it needs no other service | n/a: each record is read and mapped on its own | `CONN-TWENTY-MCP-R003` (a refused edge leaves the record and its other edges in the batch) | n/a: the key node id is a pure function of the contract and the key, so a replay lands the same node | n/a: the sync budget of the SDK bounds the run | n/a: the row reads records with the existing credential | n/a: the edge is added in the same release as the SDK 0.17 move |
