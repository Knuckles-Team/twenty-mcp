"""Serve the effects that the HTTP verb of an operation cannot state.

A write is declared with ``destructive_operation`` on its client method or on its
tool function. This module covers the client methods that change nothing although
their verb or name does not say so, and the closed reply of the OAuth discovery.
"""

from typing import Any

from mcp.types import ToolAnnotations
from scion_sdk.mcp.tool_surface import registered_tools

from twenty_mcp.api.oauth_models import OauthDiscovery
from twenty_mcp.connector_contracts import EFFECTS

#: A tool that can change Twenty, or that returns a new credential.
DESTRUCTIVE = ToolAnnotations(read_only_hint=False, destructive_hint=True)
#: A tool that changes only our own knowledge graph; it needs no approval.
OWN_WRITE = ToolAnnotations(read_only_hint=False, destructive_hint=False)
#: A tool that changes nothing.
READ = ToolAnnotations(
    read_only_hint=True, destructive_hint=False, idempotent_hint=True
)


def register_tool_effects(context: Any) -> None:
    """Serve each read of ``EFFECTS`` read-only and close the discovery reply."""
    tools = registered_tools(context.server)
    for name, effect in EFFECTS.items():
        if name in tools and effect == "read":
            title = getattr(tools[name].annotations, "title", None)
            tools[name].annotations = READ.model_copy(update={"title": title})
    discovery = tools.get("twenty_get_oauth_discovery")
    if discovery is not None:
        discovery.output_schema = OauthDiscovery.model_json_schema()
