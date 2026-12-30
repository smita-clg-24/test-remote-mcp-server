from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple calculator server")

@mcp.tool()
def add(a:int,b:int) -> int:
    """Add two numbers"""
    return a+b

@mcp.tool()
def random_number(min_val: int = 1, max_val:int = 100)->int:
    """Generate a random number between min_val and max_val"""

    return random.randint(min_val,max_val)

@mcp.resource("info://server")
def serve_info() -> str:
    """Get information about the server."""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic MCP server with math tools",
        "tools": ["add","random_number"],
        "author": "Your name"
                }
    return json.dumps(info, indent = 2)

if __name__ == "__main__":
    mcp.run(transport = "http", host = "0.0.0.0",port = 8000)
    