"""Protected Resource Metadata module.

Implements RFC 9728 Protected Resource Metadata for MCP servers
operating in cloud mode as OAuth 2.1 Resource Servers.
"""

from sso_mcp_server.metadata.resource_metadata import (
    ProtectedResourceMetadata,
    generate_metadata,
)

__all__ = [
    "ProtectedResourceMetadata",
    "generate_metadata",
]
