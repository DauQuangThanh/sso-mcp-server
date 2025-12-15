"""MCP tool for retrieving a checklist by name.

Implements the get_checklist tool per mcp-tools.json contract.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from sso_mcp_server import get_logger

if TYPE_CHECKING:
    from sso_mcp_server.checklists.service import ChecklistService

_logger = get_logger("get_checklist_tool")


def get_checklist_impl(name: str, service: ChecklistService) -> dict[str, Any]:
    """Implementation of get_checklist tool.

    Retrieves a checklist by name, returning its content and metadata.

    Args:
        name: Name of the checklist to retrieve.
        service: ChecklistService instance.

    Returns:
        Dictionary with checklist data or error information.
    """
    _logger.info("get_checklist_request", checklist_name=name)

    checklist = service.get_checklist(name)

    if checklist is None:
        # Checklist not found - include available checklists in response
        available = service.get_available_names()
        _logger.warning(
            "checklist_not_found",
            requested_name=name,
            available_count=len(available),
        )
        return {
            "error": "CHECKLIST_NOT_FOUND",
            "message": f"Checklist '{name}' not found.",
            "available": available,
        }

    _logger.info(
        "checklist_retrieved",
        checklist_name=checklist["name"],
        content_length=len(checklist.get("content", "")),
    )

    return {
        "name": checklist["name"],
        "description": checklist.get("description", ""),
        "content": checklist.get("content", ""),
    }
