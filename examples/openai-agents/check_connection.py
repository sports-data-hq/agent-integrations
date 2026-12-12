"""Connect, list tools and make one call, without a model. Costs 2 credits (get_standings)."""
import asyncio
import os

from agents.mcp import MCPServerStreamableHttp


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="SportsDataHQ",
        params={"url": "https://mcp.sportsdatahq.com/mcp", "headers": {"x-api-key": os.environ["SDHQ_API_KEY"]}},
    ) as server:
        print([t.name for t in await server.list_tools()])
        result = await server.call_tool("run_tool", {"sport": "soccer", "tool": "get_standings", "arguments": {}})
        print(result.content[0].text[:200])


if __name__ == "__main__":
    asyncio.run(main())
