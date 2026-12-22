# CONN-TWENTY-MCP — Research

## Grounding

- Batches: `twenty_mcp/api/api_client_crm.py:47` refuses more than 60 records in one batch.
- Duplicates: `twenty_mcp/api/api_client_crm.py:166` (`find_duplicates`) asks the service.
- Consent: no file under `twenty_mcp` holds a consent or suppression record; `CONN-TWENTY-MCP-R004.3` adds them.

## Assumptions

- A-1: The service accepts custom objects through its metadata API. Status: decided D-2. Decision: `CONN-TWENTY-MCP-R004.1` reads the metadata first and refuses with `PERMISSION_DENIED` when the key may not change it.

## Gap sweep

- crud: n/a: the connector stores no record
- consumers: `CONN-TWENTY-MCP-R004.6`
- config: n/a: the suppression key is a secret reference of the SDK settings
- docs: n/a: the tool descriptions and the README table document the tools
- observability: n/a: the SDK records each call without its values
- security-privacy: `CONN-TWENTY-MCP-R004.3`
- performance: n/a: bounded pages under the SDK limits
- deploy: n/a: a connector release carries it
- non-goals: n/a: the connector sends no message

## Contradictions

- same-repo: none found
- cross-repo-index: none found
- constitution: none found
- ecosystem-boundaries: none found

## Decisions

- D-1: Consent and suppression are objects and not fields, because one person has one state per channel and each needs evidence.
- D-2: The schema run is explicit and confirmed.
- D-3: Design of `CONN-TWENTY-MCP-R004`: one module `twenty_mcp/mcp/mcp_outreach.py`, one key function, no state in the connector.

## Alternatives

- Sending from the workflow part of the service. Rejected: the host gate could not check eligibility or approval.

## Review

- Author: spec group home
- Reviewer: pending
