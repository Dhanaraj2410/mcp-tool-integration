
import asyncio
from mcp import Client
from server import mcp

async def main():
    async with Client(mcp) as client:
        result = await client.call_tool(
            "add_numbers",
            {"a": 10, "b": 20}
        )
        print("Addition:", result.structured_content["result"])

        student = await client.call_tool("get_student", {})

        print("Student:", student.content[0].text)

asyncio.run(main())
