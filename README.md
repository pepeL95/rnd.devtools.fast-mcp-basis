# Fast MCP Basis

Minimal FastMCP server scaffold designed to stay easy to extend.

## Architecture

- `src/server/app.py`: creates the FastMCP app and exposes `mcp`
- `src/server/tools/`: small registration modules for MCP tools
- `tests/test_health.py`: in-memory smoke test for the `health` tool

The pattern is intentionally simple:

1. `create_mcp()` builds the server.
2. Tool modules register themselves with decorators.
3. Tests use `fastmcp.Client` against the in-memory app.

## Quick Start

```bash
conda env create -f environment.yml
conda activate fast-mcp-basis
python -m server
```

In another shell, you can inspect or call the server with the FastMCP CLI:

```bash
fastmcp list src/server/app.py:mcp
fastmcp call src/server/app.py:mcp health --json
```

## Test

```bash
pytest
```
