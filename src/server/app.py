from pathlib import Path
import sys

from fastmcp import FastMCP

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from server.tools import register_tools
else:
    from .tools import register_tools


def create_mcp() -> FastMCP:
    """Build the FastMCP application."""
    app = FastMCP(
        name="Fast MCP Basis",
        instructions="Use the available tools to inspect and validate server health.",
    )
    register_tools(app)
    return app


mcp = create_mcp()
server = mcp
app = mcp


def main() -> None:
    """Run the MCP server over the default transport."""
    mcp.run()
