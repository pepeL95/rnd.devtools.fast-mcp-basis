from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version

from fastmcp import FastMCP


def _package_version() -> str:
    try:
        return version("fast-mcp-basis")
    except PackageNotFoundError:
        return "0.1.0-dev"


def register_health_tool(app: FastMCP) -> None:
    """Register health-related tools."""

    @app.tool
    def health() -> dict[str, str]:
        """Return a small health payload for validation and smoke tests."""
        return {
            "status": "ok",
            "server": app.name,
            "version": _package_version(),
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        }
