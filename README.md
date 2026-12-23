# MCP Tool Integration

Examples for integrating Python MCP tools with local and Gemini-powered clients.

## Projects

- **MCP1**: Minimal MCP server and local client demonstration.
- **MCP2**: Gemini function-calling client backed by MCP tools.
- **MCP3**: Advanced student assistant with MCP student, marks, and grade tools.

## Setup

Create a virtual environment and install dependencies for the project you want to run.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

## Run MCP1

Install the dependencies and run the server and client from separate terminals:

```powershell
pip install -r MCP1\requirements.txt
python MCP1\server.py
python MCP1\client.py
```
