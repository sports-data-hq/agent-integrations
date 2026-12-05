"""NFL passing EPA leaders with their team's record.

Joins nfl_get_player_leaders (stat=passing_epa, QBs) to nfl_get_standings.

Run (needs ENDZONEAPI_API_KEY or SDHQ_API_KEY):
    python nfl_passing_epa_leaders.py

Cost: 5 + 2 = 7 credits.
"""
import json

from langchain_sportsdatahq import SportsDataHQToolkit


def run(client=None, limit: int = 8) -> str:
    tools = {t.name: t for t in SportsDataHQToolkit(sports=["nfl"], client=client).get_tools()}
    leaders = json.loads(tools["nfl_get_player_leaders"].invoke(
        {"stat": "passing_epa", "position": "QB", "limit": limit}))
    standings = json.loads(tools["nfl_get_standings"].invoke({}))
    record = {t["team"]: t for t in standings["standings"]}
    out = ["NFL %s season: passing EPA leaders (QBs, regular season)" % leaders["season"], ""]
    out.append("%-3s %-20s %-4s %5s %9s  %s" % ("#", "Player", "Team", "Games", "EPA", "Team record"))
    for p in leaders["leaders"]:
        t = record.get(p["team"])
        rec = "%d-%d" % (t["wins"], t["losses"]) + ("-%d" % t["ties"] if t["ties"] else "") if t else "n/a"
        out.append("%-3d %-20s %-4s %5d %9.1f  %s" % (p["rank"], p["name"], p["team"], p["games"], p["value"], rec))
    return "\n".join(out)


if __name__ == "__main__":
    print(run())
