import asyncio

from fastmcp import Client

from server import create_mcp


def test_health_tool_returns_ok_status() -> None:
    async def scenario() -> None:
        async with Client(create_mcp()) as client:
            result = await client.call_tool("health", {})

        assert isinstance(result.data, dict)
        assert result.data["status"] == "ok"
        assert result.data["server"] == "Fast MCP Basis"
        assert "timestamp_utc" in result.data

    asyncio.run(scenario())
