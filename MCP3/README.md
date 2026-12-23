# MCP3: Advanced Gemini Student Assistant

An MCP-backed Gemini assistant for retrieving student profiles, calculating marks, and determining grades.

## Features

- Student profile lookup for Rahul and Priya.
- Total marks and percentage calculation.
- Grade calculation from a percentage.
- MCP and Gemini tool-call logging.
- Conversational chat with an MCP-focused system instruction.
- Graceful handling of unknown students.

## Available MCP Tools

### `get_student`

Accepts a student name and returns the profile and subject marks.

### `calculate_marks`

Accepts a student name and returns total marks, maximum marks, and percentage.

### `calculate_grade`

Accepts a percentage and returns a grade.

## Project Files

- `server.py` - Stores student records and defines MCP tools.
- `gemini_client.py` - Configures Gemini chat and MCP tool wrappers.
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
pip install -r MCP3\requirements.txt
copy MCP3\.env.example MCP3\.env
```

Add your Gemini API key to `MCP3\.env`:

```dotenv
GEMINI_API_KEY=your-gemini-api-key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit `.env` files or API keys.

## Run

```powershell
python MCP3\gemini_client.py
```

Example prompts:

```text
Get Rahul's student profile.
Calculate Priya's marks and percentage.
What grade is 82 percent?
```

Type `exit` to stop the assistant.

## Grade Thresholds

| Percentage | Grade |
|---:|---|
| 90 or above | A |
| 80 to 89.99 | B |
| 70 to 79.99 | C |
| 60 to 69.99 | D |
| Below 60 | Needs improvement |
