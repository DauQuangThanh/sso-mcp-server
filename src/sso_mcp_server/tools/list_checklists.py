"""MCP tool for listing all available checklists.

Implements the list_checklists tool per mcp-tools.json contract.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from sso_mcp_server import get_logger

if TYPE_CHECKING:
    from sso_mcp_server.checklists.service import ChecklistService

_logger = get_logger("list_checklists_tool")


def list_checklists_impl(service: ChecklistService) -> dict[str, Any]:
    """Implementation of list_checklists tool.

    Lists all available checklists with their metadata.

    Args:
        service: ChecklistService instance.

    Returns:
        Dictionary with list of checklists.
    """
    _logger.info("list_checklists_request")

    checklists = service.list_checklists()

    _logger.info("checklists_listed", count=len(checklists))

    return {
        "checklists": checklists,
        "count": len(checklists),
    }
