import os

from mcp.server.fastmcp import FastMCP

# 根据传输协议类型决定初始化参数
transport = os.environ.get("MCP_TRANSPORT", "sse")

if transport == "sse":
    # SSE模式需要port
    port = int(os.environ.get("MCP_SERVER_PORT", "8000"))
    mcp = FastMCP(
        "MCP Server",
        port=port,
    )
else:
    # stdio模式不需要port
    mcp = FastMCP("MCP Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"