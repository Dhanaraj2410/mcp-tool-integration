# MCP1: Basic MCP Server and Client

A minimal Python example that demonstrates how an MCP server exposes tools and how an MCP client calls them.

## Features

- `add_numbers(a, b)`: Adds two integers.
- `get_student()`: Returns a sample student dictionary.
- In-process MCP client/server communication.

## Project Files

- `server.py` - Defines the MCP server and tools.
- `client.py` - Connects to the server and calls both tools.
- `requirements.txt` - Python dependencies.

## Prerequisites

- Python 3.10 or newer
- The `mcp` Python package

## Setup

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r MCP1\requirements.txt
```

## Run

Open a terminal in the repository root and run:

```powershell
python MCP1\client.py
```

## Expected Output

The client prints the addition result and the sample student information:

```text
Addition: 30
Student: {'name': 'Rahul', 'age': 22, 'skill': 'Python'}
```

## How It Works

1. `server.py` creates an `MCPServer`.
2. The `@mcp.tool()` decorators expose Python functions as MCP tools.
3. `client.py` creates an MCP client and calls the tools by name.
