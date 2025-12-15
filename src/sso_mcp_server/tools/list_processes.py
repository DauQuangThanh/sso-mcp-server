"""MCP tool for listing all available processes.

Implements the list_processes tool per mcp-tools.json contract.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from sso_mcp_server import get_logger

if TYPE_CHECKING:
    from sso_mcp_server.processes.service import ProcessService

_logger = get_logger("list_processes_tool")


def list_processes_impl(service: ProcessService) -> dict[str, Any]:
    """Implementation of list_processes tool.

    Lists all available development processes with metadata (name, description).
    Does not return full content.

    Args:
        service: ProcessService instance.

    Returns:
        Dictionary with processes list, count, and optional message.
    """
    _logger.info("list_processes_request")

    processes = service.list_processes()

    result: dict[str, Any] = {
        "processes": processes,
        "count": len(processes),
    }

    if len(processes) == 0:
        result["message"] = "No processes found. Add .md files to the process directory."

    _logger.info("processes_listed", count=len(processes))

    return result
