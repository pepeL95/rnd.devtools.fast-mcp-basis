from fastmcp import FastMCP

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


def main() -> None:
    """Run the MCP server over the default transport."""
    mcp.run()
