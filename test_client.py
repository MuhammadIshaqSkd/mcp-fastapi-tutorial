"""
MCP Test Client
===============

This script tests our MCP server.
It connects to the server directly and calls the registered tools.

Make sure server.py is running before executing this script!
"""

import asyncio
from mcp.client.session import ClientSession
from mcp.client.sse import sse_client


async def main():
    # Connect to the server using SSE transport
    server_url = "http://localhost:8080/sse"

    print("=" * 50)
    print("MCP Client - Connecting to server...")
    print("=" * 50)

    async with sse_client(server_url) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            # Step 1: Initialize connection
            await session.initialize()
            print("\n✅ Connection successful!")

            # Step 2: List available tools
            print("\n📋 Available Tools:")
            print("-" * 30)
            tools = await session.list_tools()
            for tool in tools.tools:
                print(f"  🔧 {tool.name}: {tool.description}")

            # Step 3: Call the "greet" tool
            print("\n🎯 Calling 'greet' tool...")
            result = await session.call_tool("greet", {"name": "Mishaq"})
            print(f"  Result: {result.content[0].text}")

            # Step 4: Call the "add_numbers" tool
            print("\n🎯 Calling 'add_numbers' tool...")
            result = await session.call_tool("add_numbers", {"a": 15, "b": 27})
            print(f"  Result: {result.content[0].text}")

            # Step 5: Call the "get_current_time" tool
            print("\n🎯 Calling 'get_current_time' tool...")
            result = await session.call_tool("get_current_time", {})
            print(f"  Result: {result.content[0].text}")

            print("\n" + "=" * 50)
            print("🎉 All tools called successfully!")
            print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())
