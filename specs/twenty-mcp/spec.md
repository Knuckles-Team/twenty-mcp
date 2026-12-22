# CONN-TWENTY-MCP — Twenty CRM connector

Owner: twenty-mcp. Cross-repo IDs: SCION-CONNECTOR-CONTROL-R030.1.
Public provenance: https://github.com/Knuckles-Team/scion-sdk/pull/192

## Purpose and user stories

An operator calls Twenty CRM through MCP tools. Each tool maps to one API operation. The connector sends its GraphQL calls through the shared SDK client.

## Why a new spec

I searched `specs/` in this repository with `git grep -n GraphQL -- specs`. It held only the template. No spec owns the Twenty connector, so this spec is new.

## Overlap check

Considered: `erpnext-agent` (its leads belong to an accounting and resource planning system, and its contacts follow accounting records), `listmonk-api` (it sends campaigns and holds their subscribers, not companies and opportunities) and `prospector-connector` (it reads public sources and keeps nothing). None calls the Twenty API or holds the sales pipeline with consent, so this connector does.

## Scope and interfaces

The connector owns the object endpoint `/graphql` and the core endpoint `/metadata`. It sends an `Origin` header on both. It sends `Authorization` only when a token exists. The SDK owns the client mechanics. Non-goal: changing any MCP tool.

## Open questions

- None.

## Delivery mapping

Component: twenty-mcp connector
Part: conn.business.twenty-mcp — twenty-mcp

Code: ../../twenty_mcp/__init__.py

## User Scenarios & Testing

### User Story 1 - Shared GraphQL client (Priority: P1)

The fleet operator and the engine rely on this behaviour of `twenty-mcp`: The connector must send GraphQL calls through the SDK shared GraphQL client. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `twenty-mcp` connector built from the default branch, **When** `tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing` runs, **Then** `tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing` shows two endpoints, Origin on both, and token-only Authorization.

### User Story 2 - Prepare lawful outreach (Priority: P1)

A small business imports prospects, respects every opt-out and hands won work to billing.

**Acceptance Scenarios**:

1. **Given** a prospect without a source, **When** it is imported, **Then** it refuses (`CONN-TWENTY-MCP-R004.2`).
2. **Given** an opt-out, **When** the person is deleted and imported again, **Then** the suppression still applies (`CONN-TWENTY-MCP-R004.3`).

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.
- One address belongs to two people: an opt-out applies to the address, so both are suppressed (`CONN-TWENTY-MCP-R004.3`).

## Requirements

- **FR-001**: Shared GraphQL client. Rows: `CONN-TWENTY-MCP-R001`.
- **FR-002**: The customer system holds prospects, consent, suppression, drafts and the handoff. Rows: `CONN-TWENTY-MCP-R004`.

## Success Criteria

- **SC-001**: `tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing` shows two endpoints, Origin on both, and token-only Authorization. Rows: `CONN-TWENTY-MCP-R001`.
- **SC-002**: No served tool of this connector sends a message. Rows: `CONN-TWENTY-MCP-R004.4`.

## Assumptions

- The `twenty-mcp` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-TWENTY-MCP-R001` | plan.md Production caller chain | T-001 | tests/test_twenty_gql.py::test_shared_client_two_endpoints_origin_auth_and_routing |

## Cross-connector use cases

### CQ-1 Which customers hold a commitment on a service?

Joins Company from twenty-mcp with Contract from salesforce-agent and CmdbBusinessService from servicenow-api.

- Join keys: the shared customer key `customer:{domain}` of the customer-commitment-link contract, the primary web domain in lower case; the service key `service:{name}` joins the contract to the business service.
- OWL: `twenty:commitsService` is a sub-property of `core:coversService` with domain `core:Company` and range `core:LinkKey`; the engine derives the join over `hasLinkKey`.
- SHACL: each Company has at most one commitsService per web domain; the key matches `customer:[a-z0-9.-]+`.
- UQL: match (c:Company)-[:commitsService]->(k:LinkKey)<-[:commitsService]-(t:Contract) return c.name, t.name

### CQ-2 Which companies have a customer account and an open opportunity?

Joins Company and Opportunity from twenty-mcp with Account from salesforce-agent and Contact from nextcloud-agent.

- Join keys: the shared customer key `customer:{domain}`.
- OWL: `core:coversService` is derived over the key for each reference class.
- SHACL: a key node has a contract and a key property, both strings, and at least one reference.
- UQL: match (c:Company)-[:commitsService]->(k:LinkKey)<-[:commitsService]-(a:Account), (o:Opportunity)-[:opportunityFor]->(c) return c.name, count(o)

### CQ-3 Which customers are covered by a commitment page?

Joins Company from twenty-mcp with ConfluencePage from atlassian-agent and FactSheet from leanix-agent.

- Join keys: the shared customer key `customer:{domain}` and the service key `service:{name}`.
- OWL: `core:coversService` links each reference record to the same key node.
- SHACL: a company with no web domain emits no key edge.
- UQL: match (c:Company)-[:commitsService]->(k:LinkKey)<-[:commitsService]-(p:ConfluencePage) return c.name, p.title
