# CONN-TWENTY-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: twenty-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `twenty-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: twenty-mcp connector
Part: conn.business.twenty-mcp — twenty-mcp

Code: ../../twenty_mcp/__init__.py

## Why a new spec

Searched `specs/` of `twenty-mcp` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `twenty-mcp`: `pyproject.toml` declares `twenty-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `twenty-mcp` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### User Story 2 - Surface completeness (Priority: P1)

The fleet operator and the engine rely on this behaviour of `twenty-mcp`: every served tool carries its skill, prompt and tool-use contract, and the ontology rolls up to the core ontology. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `twenty-mcp` connector built from the default branch, **When** `tests/test_surface_contracts.py` runs, **Then** the SDK surface check reports no gap and the roll-up check reports no orphan class.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.
- If `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: Pack extends only the core ontology. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003`.
- **FR-003**: CRM administrator agent: keep the workspace schema, access and integrations correct and documented. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R005`.
- **FR-004**: Data steward agent: keep CRM data clean, de-duplicated and mirrored in the knowledge graph. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R006`.
- **FR-005**: Twenty operator agent. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R007`.
- **FR-006**: Sales representative agent. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R008`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003`.
- **SC-003**: The prompt `twenty-crm-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R005`.
- **SC-004**: The prompt `twenty-data-steward` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `twenty-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `twenty-sales-representative` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R008`.

## Assumptions

- The `twenty-mcp` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R005` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-TWENTY-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
