"""An OpenAI Agents SDK agent on the SportsDataHQ hosted MCP server.

Your process connects to the server (streamable HTTP), lists its tools and forwards the agent's calls.
The hub root exposes four tools that reach every sport: list_sports, find_tool, describe_tool, run_tool.

    pip install openai-agents
    export SDHQ_API_KEY=sk_sdhq_...   # free key: https://app.sportsdatahq.com/signup
    export OPENAI_API_KEY=...
    python agent_mcp.py "Show the Premier League top four and their goal difference."
"""
import asyncio
import os
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

QUESTION = " ".join(sys.argv[1:]) or "Which NHL team has the most points, and what is its goal differential?"


async def main() -> None:
    async with MCPServerStreamableHttp(
        name="SportsDataHQ",
        params={
            "url": "https://mcp.sportsdatahq.com/mcp",
            "headers": {"x-api-key": os.environ["SDHQ_API_KEY"]},
        },
        # The hub root's four tools rarely change, so caching the list is safe.
        cache_tools_list=True,
    ) as server:
        agent = Agent(
            name="Sports analyst",
            instructions=(
                "Answer with numbers from the sports tools, never from memory. "
                "Use find_tool, then describe_tool, then run_tool. Say which tool you used. "
                "Odds are market information: describe them, do not recommend wagers."
            ),
            mcp_servers=[server],
        )
        result = await Runner.run(agent, QUESTION)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
