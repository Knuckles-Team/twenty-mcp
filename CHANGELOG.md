# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.4.0] - 2026-12-22

### Breaking
- A call that changes Twenty or issues a credential needs an approval reference, and a typed one also `confirm`. This covers every create, update, delete and batch tool, the token tools, `twenty_register_oauth_client`, `twenty_provision_api_key`, `twenty_request_metadata` and `twenty_execute_gql`. `twenty_ingest_records` still runs without an approval (CONN-TWENTY-MCP-R005).
- `twenty_graphql` runs queries only and needs no approval. It refuses a document that holds a mutation or a subscription (`GRAPHQL_MUTATION_REFUSED`); use `twenty_execute_gql`, which now takes an `operation_name` (CONN-TWENTY-MCP-R006).
- `twenty_get_oauth_discovery` returns only the RFC 8414 fields and fails on a reply without an issuer.
- `twenty_validate_webhook_signature` has the tag `webhook_api` and the switch `WEBHOOK_APITOOL` in place of the OAuth ones.

### Added
- The company source links each company to the customer key of its web domain through the `customer-commitment-link` contract (reference edge `commitsService`) (CONN-TWENTY-MCP-R003).

### Changed
- Each tool is served with the effect of its code: 31 destructive, 1 `write` (the graph ingest) and 21 read-only (CONN-TWENTY-MCP-R005).
- Moved to scion-sdk 0.17.

### Fixed
- The wheel no longer installs the `tests` folder (CONN-TWENTY-MCP-R007).

## [2.3.10] - 2026-12-03

### Changed
- Record the core-only ontology pack row; the pack and its bound tests are already in place.

## [2.3.9] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.3.8] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.3.5] - 2026-10-24

### Changed
- Central connector migration: requires `agent-connector-sdk>=0.5.4`; server bootstrap, version, containers, ontology artifacts, security scaffold and pre-commit config are provided centrally.

## [0.15.0] - 2026-05-25
### Added
- Initial dynamic facade API client implementation.
- FastMCP server entry points and modular tools.
- Rich documentation templates, including standardized environment configuration.
- Complete test suite validating startup and facade execution.
- Standardized MIT License.
