import asyncio
import json
import os

from google import genai
from google.genai import types
from mcp import Client

# Import the server defined in server.py
from server import mcp


# Connect to Gemini using your API key
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

gemini = genai.Client(api_key=api_key)

# You can change this to another model available to your account
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# Connect to MCP and execute a requested tool
async def call_mcp_tool(tool_name, arguments):
    async with Client(mcp) as client:
        return await client.call_tool(tool_name, arguments)


# Python function exposed to Gemini
def add_numbers(a: int, b: int) -> int:
    print(f"\n[MCP TOOL CALLED] add_numbers(a={a}, b={b})")

    result = asyncio.run(
        call_mcp_tool("add_numbers", {"a": a, "b": b})
    )

    if result.is_error:
        raise RuntimeError("MCP addition tool failed")

    if result.structured_content is not None:
        return result.structured_content["result"]

    return int(result.content[0].text)


def get_student() -> dict:
    print("\n[MCP TOOL CALLED] get_student()")

    result = asyncio.run(
        call_mcp_tool("get_student", {})
    )

    if result.is_error:
        raise RuntimeError("MCP student tool failed")

    if result.structured_content is not None:
        return result.structured_content

    return json.loads(result.content[0].text)

    
# Start the chatbot
def main():
    print("Gemini + MCP Assistant")
    print("Ask a question or type 'exit' to stop.")

    while True:
        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            break

        if not question:
            continue

        try:
            response = gemini.models.generate_content(
                model=MODEL,
                contents=question,
                config=types.GenerateContentConfig(
                    tools=[add_numbers, get_student]
                )
            )

            print("Gemini:", response.text)

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
