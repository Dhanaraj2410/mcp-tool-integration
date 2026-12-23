# MCP Tool Integration

Examples for integrating Python MCP tools with local and Gemini-powered clients.

## Projects

- [MCP1](MCP1/README.md): Minimal MCP server and local client demonstration.
- [MCP2](MCP2/README.md): Gemini function-calling client backed by MCP tools.
- [MCP3](MCP3/README.md): Advanced student assistant with MCP student, marks, and grade tools.

## Setup

Create a virtual environment and install the dependencies for the project you want to run.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r MCP1\requirements.txt
```

## Run MCP1

Start the MCP server and local client from separate terminals:

```powershell
python MCP1\server.py
python MCP1\client.py
```

## Run MCP2

Install the Gemini dependencies, copy the environment template, and add your API key:

```powershell
pip install -r MCP2\requirements.txt
copy MCP2\.env.example MCP2\.env
python MCP2\gemini_client.py
```

## Run MCP3

Install the advanced example dependencies and start the Gemini student assistant:

```powershell
pip install -r MCP3\requirements.txt
copy MCP3\.env.example MCP3\.env
python MCP3\gemini_client.py
```
