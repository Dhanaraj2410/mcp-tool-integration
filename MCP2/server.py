
from mcp.server import MCPServer

# Create the MCP server
mcp = MCPServer("My First MCP Server")


# Tool 1: Addition
@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


# Tool 2: Student information
@mcp.tool()
def get_student() -> dict:
    """Return student information."""
    return {
        "name": "Rahul",
        "age": 22,
        "skill": "Python"
    }
