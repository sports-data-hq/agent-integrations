"""A CrewAI agent using the hosted DunkAPI MCP server (NBA)."""
import os

from crewai import Agent, Crew, Task
from crewai_tools import MCPServerAdapter

server = {
    "url": "https://mcp.dunkapi.com/mcp",
    "transport": "streamable-http",
    "headers": {"x-api-key": os.environ["DUNKAPI_API_KEY"]},
}

if __name__ == "__main__":
    with MCPServerAdapter(server) as tools:
        analyst = Agent(
            role="NBA data analyst",
            goal="Answer questions about NBA games and players from the data.",
            backstory="You use the DunkAPI tools and cite the numbers you read.",
            tools=tools,
        )
        task = Task(
            description="Which NBA games are scheduled in the next two days? List teams and start times.",
            expected_output="A list of games.",
            agent=analyst,
        )
        print(Crew(agents=[analyst], tasks=[task]).kickoff())
