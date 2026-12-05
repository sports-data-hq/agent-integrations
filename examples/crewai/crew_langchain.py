"""A two-agent CrewAI crew that reads SportsDataHQ data through the LangChain tools."""
from crewai import Agent, Crew, Task
from crewai.tools import BaseTool as CrewBaseTool
from langchain_sportsdatahq import SportsDataHQToolkit


def to_crewai(lc_tool) -> CrewBaseTool:
    """Wrap a LangChain tool as a CrewAI tool, keeping its name, description and argument schema."""

    class Wrapped(CrewBaseTool):
        name: str = lc_tool.name
        description: str = lc_tool.description
        args_schema: type = lc_tool.args_schema

        def _run(self, **kwargs) -> str:
            return lc_tool.invoke({k: v for k, v in kwargs.items() if v is not None})

    return Wrapped()


tools = [to_crewai(t) for t in SportsDataHQToolkit(sports=["nba", "nhl"]).get_tools()]

analyst = Agent(
    role="Sports data analyst",
    goal="Report what the data says about today's games, with the numbers.",
    backstory="You read schedules, standings and market probabilities and describe them plainly.",
    tools=tools,
)
task = Task(
    description=(
        "Find tonight's NBA and NHL games. For two of them, give each team's standing and the "
        "market's implied probability for the game. State that prices are market information only."
    ),
    expected_output="A short table per game with team, record and implied probability.",
    agent=analyst,
)

if __name__ == "__main__":
    print(Crew(agents=[analyst], tasks=[task]).kickoff())
