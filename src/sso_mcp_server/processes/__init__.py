"""Process query module for SSO MCP Server.

This module provides functionality to query development process documentation
stored as markdown files with YAML frontmatter.
"""

from sso_mcp_server.processes.discovery import discover_processes
from sso_mcp_server.processes.parser import normalize_name, parse_process_file
from sso_mcp_server.processes.search import SearchEngine
from sso_mcp_server.processes.service import ProcessService

__all__ = [
    "ProcessService",
    "SearchEngine",
    "discover_processes",
    "normalize_name",
    "parse_process_file",
]
