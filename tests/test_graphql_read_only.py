"""``twenty_graphql`` runs queries only (CONN-TWENTY-MCP-R006)."""

import asyncio
import json

import pytest
import requests
from fastmcp import Client
from scion_sdk.connector import build_server

from twenty_mcp.api_client import Api

pytestmark = pytest.mark.spec("CONN-TWENTY-MCP-R006")

MUTATION = "mutation Hidden { deletePerson(id: 1) { id } }"


@pytest.fixture
def sent(monkeypatch):
    """The body of each HTTP request that leaves the process."""
    bodies = []

    def send(self, request, **kwargs):
        bodies.append(json.loads(request.body))
        response = requests.Response()
        response.status_code = 200
        response.headers["Content-Type"] = "application/json"
        response._content = b'{"data": {"people": []}}'
        response.request = request
        response.url = request.url
        return response

    monkeypatch.setenv("TWENTY_URL", "http://localhost:3000")
    monkeypatch.setenv("TWENTY_TOKEN", "test_token")
    monkeypatch.setattr(requests.Session, "send", send)
    return bodies


def _query(document, operation_name=None):
    args = ["--transport", "stdio", "--auth-type", "none"]
    server = build_server("twenty_mcp", command_args=args)[1]
    arguments = {"query": document, "operation_name": operation_name}

    async def call():
        async with Client(server) as client:
            return await client.call_tool("twenty_graphql", arguments)

    return asyncio.run(call()).structured_content


@pytest.mark.parametrize(
    ("document", "operation_name"),
    [
        (MUTATION, None),
        ("subscription { personChanged { id } }", None),
        ("query Safe { people { id } } " + MUTATION, "Safe"),
        ("query Safe { people { id } } " + MUTATION, "Hidden"),
        ("mutation query { deletePerson(id: 1) { id } }", "query"),
        ("# query only\nfragment F on Person { id } " + MUTATION, None),
    ],
)
def test_a_document_with_a_mutation_or_subscription_sends_nothing(
    sent, document, operation_name
) -> None:
    reply = _query(document, operation_name)
    assert "GRAPHQL_MUTATION_REFUSED" in json.dumps(reply)
    assert sent == []


@pytest.mark.parametrize(
    ("document", "operation_name"),
    [
        ("{ people { id } }", None),
        ("query A { people { id } } query B { companies { id } }", "B"),
        ("# mutation { deletePerson }\nquery { people { id } }", None),
        ('query { people(filter: "mutation { x }") { id } }', None),
        ("query mutation { mutation: people { id } }", "mutation"),
    ],
)
def test_a_query_runs_without_an_approval(sent, document, operation_name) -> None:
    reply = _query(document, operation_name)
    assert "error" not in json.dumps(reply)
    assert len(sent) == 1
    assert sent[0].get("operationName") == operation_name


def test_a_document_that_does_not_parse_sends_nothing(sent) -> None:
    assert "error" in json.dumps(_query("query { people { id } mutation {"))
    assert sent == []


def test_the_mutation_tool_names_the_operation(sent) -> None:
    client = Api("http://localhost:3000")
    client.execute_gql("query Safe { people { id } } " + MUTATION, None, "Hidden")
    assert sent[0]["operationName"] == "Hidden"
