from fastmcp import FastMCP

from .health import register_health_tool


def register_tools(app: FastMCP) -> None:
    """Register all MCP tools on the application."""
    register_health_tool(app)
