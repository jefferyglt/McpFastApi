import asyncio
from fastmcp import Client


async def main():

    async with Client("http://127.0.0.1:8079/mcp/") as client:  # connect MCP server

        tools = await client.list_tools()
        print("Generated Tools:")
        for tool in tools:
            print(f"- {tool.name}")
        print("\nCalling tool...")
        data = await client.call_tool("get_product", {"product_id": 1})
        data = data.content[0].text
        print(f"Result:\t{data}")


if __name__ == "__main__":
    asyncio.run(main())
