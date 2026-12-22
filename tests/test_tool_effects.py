"""Every served tool states the effect of what its code does (CONN-TWENTY-MCP-R005)."""

import asyncio

import pytest
from fastmcp import Client
from mcp.shared.exceptions import MCPError
from scion_sdk.connector import build_server
from scion_sdk.mcp.destructive import is_declared_destructive
from scion_sdk.mcp.tool_surface import registered_tools

from twenty_mcp.api_client import Api
from twenty_mcp.connector_contracts import EFFECTS
from twenty_mcp.mcp import mcp_ingest

pytestmark = pytest.mark.spec("CONN-TWENTY-MCP-R005")

#: Tools that send a change to Twenty, can send any request, or return a new credential.
DESTRUCTIVE = {
    f"twenty_{action}_{thing}"
    for action in ("create", "update", "delete")
    for thing in (
        "company",
        "metadata_field",
        "metadata_object",
        "metadata_relation",
        "opportunity",
        "person",
        "record",
    )
} | {
    "twenty_batch_create_records",
    "twenty_batch_delete_records",
    "twenty_batch_update_records",
    "twenty_client_credentials_oauth_token",
    "twenty_exchange_oauth_token",
    "twenty_execute_gql",
    "twenty_provision_api_key",
    "twenty_refresh_oauth_token",
    "twenty_register_oauth_client",
    "twenty_request_metadata",
}

#: Tools that change only our own knowledge graph.
OWN_WRITES = {"twenty_ingest_records"}

#: Tools that only read or compute.
READS = {
    "twenty_discover_graphql_schema",
    "twenty_find_duplicates",
    "twenty_find_records",
    "twenty_get_companies",
    "twenty_get_company",
    "twenty_get_metadata",
    "twenty_get_metadata_field",
    "twenty_get_metadata_fields",
    "twenty_get_metadata_object",
    "twenty_get_metadata_objects",
    "twenty_get_metadata_relation",
    "twenty_get_metadata_relations",
    "twenty_get_oauth_discovery",
    "twenty_get_opportunities",
    "twenty_get_opportunity",
    "twenty_get_people",
    "twenty_get_person",
    "twenty_get_record",
    "twenty_get_records",
    "twenty_graphql",
    "twenty_validate_webhook_signature",
}


@pytest.fixture
def server(monkeypatch):
    monkeypatch.setenv("TWENTY_URL", "http://localhost:3000")
    monkeypatch.setenv("TWENTY_TOKEN", "test_token")
    monkeypatch.delenv("SCION_ALLOW_DESTRUCTIVE", raising=False)
    args = ["--transport", "stdio", "--auth-type", "none"]
    return build_server("twenty_mcp", command_args=args)[1]


@pytest.fixture
def sent(monkeypatch):
    """The requests the client sends; each one gets a discovery reply."""
    calls = []

    def request(self, method, endpoint, params=None, data=None):
        calls.append((method, endpoint))
        return {"issuer": "http://localhost:3000", "client_secret": "not served"}

    monkeypatch.setattr(Api, "request", request)
    return calls


def _call(server, name, arguments, meta=None):
    async def call():
        async with Client(server) as client:
            return await client.call_tool(
                name, arguments, meta=meta, raise_on_error=False
            )

    return asyncio.run(call())


def test_every_tool_serves_the_effect_of_its_code(server) -> None:
    served = {tool.name: tool for tool in asyncio.run(server.list_tools())}
    assert set(served) == DESTRUCTIVE | OWN_WRITES | READS
    for name, tool in served.items():
        hints = (tool.annotations.read_only_hint, tool.annotations.destructive_hint)
        assert hints == (name in READS, name in DESTRUCTIVE), name


def test_only_the_destructive_tools_are_declared_destructive(server) -> None:
    for name, tool in registered_tools(server).items():
        method = getattr(Api, name.removeprefix("twenty_"), None)
        declared = is_declared_destructive(method or tool.fn)
        assert declared is (name in DESTRUCTIVE), name


def test_the_effects_the_verb_rule_misjudges_are_declared() -> None:
    assert EFFECTS == {
        "twenty_find_duplicates": "read",
        "twenty_ingest_records": "write",
        "twenty_validate_webhook_signature": "read",
    }


def test_a_write_without_approval_or_confirmation_sends_nothing(server, sent) -> None:
    arguments = {"object_name": "people", "data": {"name": "A"}}
    confirmed = {**arguments, "confirm": True}
    approved = {"arbora/approval_ref": "test-approval"}
    with pytest.raises(MCPError, match="approval_required"):
        _call(server, "twenty_create_record", confirmed)
    _call(server, "twenty_create_record", arguments, approved)
    assert sent == []
    _call(server, "twenty_create_record", confirmed, approved)
    assert sent == [("POST", "/rest/people")]


def test_the_graph_ingest_runs_without_an_approval(server, sent, monkeypatch) -> None:
    ingested = []

    async def ingest(records):
        ingested.append(records)
        return {"nodes": len(records)}

    monkeypatch.setitem(mcp_ingest._OBJECTS, "people", ("get_people", ingest))
    reply = _call(server, "twenty_ingest_records", {"object_name": "people"})
    assert not reply.is_error
    assert len(ingested) == 1
    assert sent == [("GET", "/rest/people")]


def test_the_discovery_reply_is_a_closed_model(server, sent) -> None:
    tools = {tool.name: tool for tool in asyncio.run(server.list_tools())}
    schema = tools["twenty_get_oauth_discovery"].output_schema
    assert schema["additionalProperties"] is False
    assert "client_secret" not in schema["properties"]
    reply = _call(server, "twenty_get_oauth_discovery", {})
    assert not reply.is_error
    assert reply.structured_content == {"issuer": "http://localhost:3000"}
