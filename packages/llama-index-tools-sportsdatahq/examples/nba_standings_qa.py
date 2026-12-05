"""NBA standings Q&A: answer common standings questions from one nba_get_standings call.

Run (needs DUNKAPI_API_KEY or SDHQ_API_KEY):
    python nba_standings_qa.py

Add --agent MODEL (for example gpt-4.1, needs llama-index-llms-openai) to hand the same tool to a LlamaIndex
FunctionAgent and ask it free-form questions. That path needs an LLM key and an agent library; the default run does not.
Cost: 2 credits.
"""
import json
import sys

from llama_index.tools.sportsdatahq import SportsDataHQToolSpec


def call(tool, args):
    """Call a LlamaIndex FunctionTool with a dict of arguments and return its text."""
    return tool.call(**args).content


def get_tool(client=None):
    tools = SportsDataHQToolSpec(sports=["nba"], client=client).to_tool_list()
    return next(t for t in tools if t.metadata.name == "nba_get_standings")


def run(client=None) -> str:
    data = json.loads(call(get_tool(client), {}))
    teams = data["standings"]
    out = ["NBA standings, season %s (%d teams)" % (data["season"], len(teams)), ""]
    for conf in ("Western", "Eastern"):
        rows = sorted((t for t in teams if t["conference"] == conf), key=lambda t: t["conference_rank"])
        out.append("%s conference, top 5" % conf)
        for t in rows[:5]:
            out.append("  %2d. %-24s %2d-%-2d  margin %+5.1f  last 10: %d-%d" % (
                t["conference_rank"], t["display_name"], t["wins"], t["losses"],
                t["avg_margin"], t["last10_wins"], 10 - t["last10_wins"]))
        out.append("")
    best_margin = max(teams, key=lambda t: t["avg_margin"])
    hot = max(teams, key=lambda t: (t["last10_wins"], t["win_pct"]))
    road = max(teams, key=lambda t: (t["away_wins"] / max(1, t["away_wins"] + t["away_losses"]), t["away_wins"]))
    out += [
        "Q: Who has the best scoring margin?   A: %s (%+.1f per game)" % (best_margin["display_name"], best_margin["avg_margin"]),
        "Q: Who is hottest over the last 10?   A: %s (%d-%d)" % (hot["display_name"], hot["last10_wins"], 10 - hot["last10_wins"]),
        "Q: Best road record?                  A: %s (%d-%d away)" % (road["display_name"], road["away_wins"], road["away_losses"]),
    ]
    return "\n".join(out)


async def run_agent(model: str, question: str) -> str:
    from llama_index.core.agent.workflow import FunctionAgent
    from llama_index.llms.openai import OpenAI  # swap for any LlamaIndex LLM

    agent = FunctionAgent(tools=[get_tool()], llm=OpenAI(model=model))
    return str(await agent.run(question))


if __name__ == "__main__":
    if "--agent" in sys.argv:
        model = sys.argv[sys.argv.index("--agent") + 1]
        import asyncio

        print(asyncio.run(run_agent(model, "Who leads the Western Conference and by how much?")))
    else:
        print(run())
