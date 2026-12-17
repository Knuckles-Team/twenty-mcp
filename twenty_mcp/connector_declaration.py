"""What Twenty CRM provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    CapabilityClaim,
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration(
    title="Twenty CRM",
    capabilities=(CapabilityClaim(id="crm", tool="twenty_get_person"),),
    dashboard=DashboardCard(
        widget_type="twenty",
        name="Twenty CRM",
        category="Business",
        icon="users",
        env_prefix="TWENTY",
    ),
)
