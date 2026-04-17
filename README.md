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
fastmcp list src/server/app.py
fastmcp call src/server/app.py health --json
```

`fastmcp run` supports `file.py:object` syntax, but `fastmcp list` and `fastmcp call`
expect the Python file path directly and discover `mcp`, `server`, or `app` from that file.

## Test

```bash
pytest
```
