"""
MCP Server - Step 1: Basic Server with Tools
=============================================

This is our first MCP server.
It exposes simple tools: greet, add_numbers, and get_current_time.

MCP Server responsibilities:
1. Register tools
2. Tell the client which tools are available
3. Execute tools when the client calls them and return results
"""

import uvicorn
from mcp.server.fastmcp import FastMCP

# ─── Create MCP Server ──────────────────────────────────────────────
# "mcp-tutorial" = server name (visible to clients)
mcp = FastMCP("mcp-tutorial")


# ─── Tool #1: Simple Greeting ───────────────────────────────────────
@mcp.tool()
def greet(name: str) -> str:
    """Greet someone by name and return a greeting message."""
    return f"Assalam-o-Alaikum, {name}! MCP Server se aapko salam!"


# ─── Tool #2: Calculator (Add two numbers) ──────────────────────────
@mcp.tool()
def add_numbers(a: int, b: int) -> str:
    """Return the sum of two numbers."""
    result = a + b
    return f"{a} + {b} = {result}"


# ─── Tool #3: Get Current Time ──────────────────────────────────────
@mcp.tool()
def get_current_time() -> str:
    """Return the current date and time."""
    from datetime import datetime
    now = datetime.now()
    return f"Current time: {now.strftime('%Y-%m-%d %H:%M:%S')}"


# ─── Server Start ───────────────────────────────────────────────────
if __name__ == "__main__":
    # Create the SSE Starlette app directly and serve with uvicorn
    app = mcp.sse_app()
    # Using port 8080 (port 8000 is occupied by another service)
    uvicorn.run(app, host="127.0.0.1", port=8080)
