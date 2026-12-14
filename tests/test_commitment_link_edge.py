"""CONN-TWENTY-MCP-R003: a company links to the customer key of its web domain."""

import pytest
from link_support import emit, key_nodes, link_edges, served_declaration
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.links import declaration_problem, get_contract, normalize_key

PACKAGE = "twenty_mcp"
SOURCE = "twenty-companies"
CONTRACT = "customer-commitment-link"


def _company(company_id: str, url: object) -> dict[str, object]:
    """One company record, in the shape the workspace API documents."""
    return {
        "id": company_id,
        "name": "Example Co",
        "updatedAt": "2026-11-01T10:00:00Z",
        "domainName": {"primaryLinkUrl": url},
    }


@pytest.mark.spec("CONN-TWENTY-MCP-R003")
def test_the_source_declares_a_reference_edge_of_the_contract() -> None:
    spec = load_declaration(PACKAGE).source(SOURCE)
    assert spec is not None
    (edge,) = spec.edges
    assert (edge.contract, edge.role) == (CONTRACT, "reference")
    assert edge.relationship == get_contract(CONTRACT).reference_relationship
    assert edge.target_field == "domainName.primaryLinkUrl"
    assert declaration_problem(CONTRACT, "reference", spec.record_type) is None


@pytest.mark.spec("CONN-TWENTY-MCP-R003")
@pytest.mark.parametrize(
    "raw",
    [
        "https://www.Example.com/",
        "example.com",
        "HTTP://EXAMPLE.COM:8080/pricing",
        " www.example.com ",
    ],
)
def test_the_emitted_key_is_the_contracts_own_key(raw: str) -> None:
    report, changes = emit(PACKAGE, SOURCE, [_company("c-1", raw)])
    key = normalize_key(get_contract(CONTRACT), raw)
    assert key == "customer:example.com"
    node_id = f"linkkey:{CONTRACT}:{key}"
    assert report.state == "completed"
    assert key_nodes(changes) == {node_id: {"contract": CONTRACT, "key": key}}
    assert link_edges(changes) == {("c-1", "commitsService", node_id)}


@pytest.mark.spec("CONN-TWENTY-MCP-R003")
def test_an_unusable_key_refuses_one_edge_and_not_the_run() -> None:
    report, changes = emit(
        PACKAGE,
        SOURCE,
        [_company("c-1", "!!!"), _company("c-2", "example.com")],
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code) == ("c-1", "LINK_KEY_INVALID")
    assert {source for source, _, _ in link_edges(changes)} == {"c-2"}


@pytest.mark.spec("CONN-TWENTY-MCP-R003")
def test_the_served_resources_declare_the_edge() -> None:
    """The declaration read back from connector://resources keeps the edge."""
    spec = served_declaration(PACKAGE).source(SOURCE)
    assert spec is not None
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        "customer-commitment-link",
        "reference",
        "commitsService",
    )
