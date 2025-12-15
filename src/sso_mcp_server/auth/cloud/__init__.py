"""Cloud mode authentication (OAuth 2.1 Resource Server).

This module implements token validation for cloud deployments where the
MCP server acts as an OAuth 2.1 Resource Server, validating incoming
Bearer tokens rather than acquiring them.
"""

from sso_mcp_server.auth.cloud.claims import TokenClaims
from sso_mcp_server.auth.cloud.jwks_client import JWKSClient
from sso_mcp_server.auth.cloud.validator import TokenValidator

__all__ = [
    "JWKSClient",
    "TokenClaims",
    "TokenValidator",
]
