"""CONCEPT:AU-ECO.messaging.native-backend-abstraction Unified ecosystem initialization dynamic check."""

from scion_sdk.connector import Connector

from twenty_mcp.api_client import Api
from twenty_mcp.auth import get_client
from twenty_mcp.tool_effects import register_tool_effects

connector = Connector(
    api=Api,
    get_client=get_client,
    tools="twenty_mcp.mcp_server",
    instructions="Twenty MCP MCP Server - Managed dynamic operations.",
    extra_registrations=(register_tool_effects,),
    transports=(
        "stdio",
        "streamable-http",
    ),
)
