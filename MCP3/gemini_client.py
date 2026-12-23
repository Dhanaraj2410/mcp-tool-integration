
import asyncio
import json
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp import Client

from server import mcp

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY missing from .env")

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
gemini = genai.Client(api_key=api_key)


async def call_mcp_tool(name, arguments):
    async with Client(mcp) as client:
        return await client.call_tool(name, arguments)


def run_mcp_tool(name, arguments):
    result = asyncio.run(call_mcp_tool(name, arguments))

    if result.is_error:
        raise RuntimeError(f"MCP tool failed: {name}")

    if result.structured_content is not None:
        return result.structured_content

    text_result = result.content[0].text
    try:
        return json.loads(text_result)
    except (json.JSONDecodeError, IndexError):
        return text_result


def get_student(student_name: str) -> dict:
    """Retrieve student profile and marks from MCP."""
    print(f"[CLIENT] Calling get_student: {student_name}")
    return run_mcp_tool(
        "get_student",
        {"student_name": student_name}
    )


def calculate_marks(student_name: str) -> dict:
    """Calculate total marks and percentage using MCP."""
    print(f"[CLIENT] Calling calculate_marks: {student_name}")
    return run_mcp_tool(
        "calculate_marks",
        {"student_name": student_name}
    )


def calculate_grade(percentage: float) -> dict:
    """Get the grade for a percentage using MCP."""
    print(f"[CLIENT] Calling calculate_grade: {percentage}")
    return run_mcp_tool(
        "calculate_grade",
        {"percentage": percentage}
    )


def main():
    print("Advanced Gemini + MCP Student Assistant")
    print("Type 'exit' to stop.")

    chat = gemini.chats.create(
        model=MODEL,
        config=types.GenerateContentConfig(
            tools=[get_student, calculate_marks, calculate_grade],
            system_instruction=(
                "You are a student assistant. Use MCP tools for student "
                "records, marks, and grades. Do not invent student data. "
                "Use returned tool results to explain performance. "
                "If a student is not found, say so clearly."
            )
        )
    )

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break
        if not question:
            continue

        try:
            response = chat.send_message(question)
            print("\nGemini:", response.text)
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
