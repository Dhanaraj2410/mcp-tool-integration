# MCP2: Gemini and MCP Tool Integration

This example connects Gemini function calling to tools provided by a local MCP server.

## Features

- Gemini conversational assistant.
- MCP `add_numbers` tool.
- MCP `get_student` tool.
- Tool calls are logged in the terminal.
- Environment-based model and API key configuration.

## Project Files

- `server.py` - Defines the MCP tools.
- `gemini_client.py` - Configures Gemini and executes MCP tools.
- `requirements.txt` - Python dependencies.
- `.env.example` - Example environment configuration.

## Prerequisites

- Python 3.10 or newer
- A Google Gemini API key
- Internet access for Gemini API requests

## Setup

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r MCP2\requirements.txt
copy MCP2\.env.example MCP2\.env
```

Add your Gemini API key to `MCP2\.env`:

```dotenv
GEMINI_API_KEY=your-gemini-api-key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit `.env` files or API keys.

## Run

```powershell
python MCP2\gemini_client.py
```

Example prompts:

```text
Add 25 and 40.
Tell me about the student.
```

Type `exit` to stop the assistant.

## How It Works

1. `server.py` exposes MCP tools.
2. `gemini_client.py` loads the API key and model settings.
3. Gemini receives Python functions as available tools.
4. Gemini may call an MCP-backed function; the wrapper executes the corresponding MCP tool.
5. Gemini uses the returned result to generate the final response.
