"""NBA standings Q&A: answer common standings questions from one nba_get_standings call.

Run (needs DUNKAPI_API_KEY or SDHQ_API_KEY):
    python nba_standings_qa.py

Add --agent MODEL (for example openai:gpt-4.1) to hand the same tool to a LangChain agent and ask
it free-form questions. That path needs an LLM key and an agent library; the default run does not.
Cost: 2 credits.
"""
import json
import sys

from langchain_sportsdatahq import SportsDataHQToolkit


def get_tool(client=None):
    tools = SportsDataHQToolkit(sports=["nba"], client=client).get_tools()
    return next(t for t in tools if t.name == "nba_get_standings")


def run(client=None) -> str:
    data = json.loads(get_tool(client).invoke({}))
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


def run_agent(model: str, question: str) -> str:
    from langchain.agents import create_agent  # or langgraph.prebuilt.create_react_agent

    agent = create_agent(model, [get_tool()])
    result = agent.invoke({"messages": [{"role": "user", "content": question}]})
    return result["messages"][-1].content


if __name__ == "__main__":
    if "--agent" in sys.argv:
        model = sys.argv[sys.argv.index("--agent") + 1]
        print(run_agent(model, "Who leads the Western Conference and by how much?"))
    else:
        print(run())
