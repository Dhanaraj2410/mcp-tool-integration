
from mcp.server import MCPServer

mcp = MCPServer("My First MCP Server")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

@mcp.tool()
def get_student() -> dict:
    """Return student information."""
    return {
        "name": "Rahul",
        "age": 22,
        "skill": "Python"
    }
