"""Load a SportsDataHQ hosted MCP server with langchain-mcp-adapters (all tools of that brand)."""
import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "dunkapi": {
                "transport": "streamable_http",
                "url": "https://mcp.dunkapi.com/mcp",
                "headers": {"x-api-key": os.environ["DUNKAPI_API_KEY"]},
            }
        }
    )
    tools = await client.get_tools()
    print(len(tools), "tools:", [t.name for t in tools][:5])


if __name__ == "__main__":
    asyncio.run(main())
