"""What Twenty provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.

The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence="Look up and change the companies, people, opportunities and custom objects in your Twenty CRM.",
    asks=(
        "Which opportunities are open for Acme, and who is the main contact?",
        "Create a person called Ada Lovelace at the company Analytical Engines.",
        "Find duplicate companies in the CRM and list them.",
    ),
    example=ProfileExample(
        tool="twenty_get_people",
        arguments={},
        text="Returns a page of contacts from the CRM; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Companies",
            can_do="List, read, create, update and delete companies.",
            tools=("twenty_get_companies", "twenty_*_company"),
        ),
        ProfilePurpose(
            purpose="People",
            can_do="List, read, create, update and delete contacts.",
            tools=("twenty_get_people", "twenty_*_person"),
        ),
        ProfilePurpose(
            purpose="Opportunities",
            can_do="List, read, create, update and delete opportunities.",
            tools=("twenty_get_opportunities", "twenty_*_opportunity"),
        ),
        ProfilePurpose(
            purpose="Any object",
            can_do="Search, read, create, update and delete records of any built-in or custom object, find duplicates, or change up to 60 at once.",
            tools=(
                "twenty_get_records",
                "twenty_*_record",
                "twenty_find_*",
                "twenty_batch_*",
            ),
        ),
        ProfilePurpose(
            purpose="Schema",
            can_do="Read the workspace's objects, fields and relations, or create, update and delete custom ones.",
            tools=(
                "twenty_get_metadata*",
                "twenty_create_metadata_*",
                "twenty_update_metadata_*",
                "twenty_delete_metadata_*",
                "twenty_request_metadata",
                "twenty_discover_graphql_schema",
            ),
        ),
        ProfilePurpose(
            purpose="GraphQL",
            can_do="Run your own GraphQL queries and mutations.",
            tools=("twenty_graphql", "twenty_execute_gql"),
        ),
        ProfilePurpose(
            purpose="Access and webhooks",
            can_do="Manage OAuth clients and tokens, create an API key and check webhook signatures.",
            tools=(
                "twenty_*oauth*",
                "twenty_provision_api_key",
                "twenty_validate_webhook_signature",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the records of a CRM object into the knowledge graph.",
            tools=("twenty_ingest_records",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="TWENTY_URL",
            required=True,
            meaning="Base address of your Twenty server (TWENTY_MCP_BASE_URL is read as a fallback).",
            example="https://crm.example.com",
        ),
        ProfileSetting(
            name="TWENTY_TOKEN",
            required=True,
            meaning="API key of a Twenty workspace.",
            example="your-api-key",
        ),
        ProfileSetting(
            name="TWENTY_MCP_USERNAME",
            required=False,
            meaning="Account e-mail used to sign in when no API key is set.",
            example="user@example.com",
        ),
        ProfileSetting(
            name="TWENTY_MCP_PASSWORD",
            required=False,
            meaning="Password of that account.",
            example="your-password",
        ),
        ProfileSetting(
            name="TWENTY_API_PREFIX",
            required=False,
            meaning="Path prefix of the REST API if your server is not at the root.",
        ),
        ProfileSetting(
            name="TWENTY_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the server certificate.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration(
    title="Twenty",
    profile=PROFILE,
    capabilities=(CapabilityClaim(id="crm", tool="twenty_get_person"),),
    dashboard=DashboardCard(
        widget_type="twenty",
        name="Twenty CRM",
        category="Business",
        icon="users",
        env_prefix="TWENTY",
    ),
)
