"""Soccer xG leaders: who is creating the best chances, and who is finishing above or below them.

Calls soccer_get_leaders for xg and for goals (Premier League by default; pass --league laliga,
seriea, bundesliga, ligue1, mls and so on).

Run (needs STRIKERAPI_API_KEY or SDHQ_API_KEY):
    python soccer_xg_leaders.py [--league laliga]

Cost: 5 + 5 = 10 credits.
"""
import json
import sys

from langchain_sportsdatahq import SportsDataHQToolkit


def run(client=None, league=None, limit: int = 8) -> str:
    tool = next(t for t in SportsDataHQToolkit(sports=["soccer"], client=client).get_tools()
                if t.name == "soccer_get_leaders")
    extra = {"league": league} if league else {}
    xg = json.loads(tool.invoke({"stat": "xg", "limit": limit, **extra}))
    goals = json.loads(tool.invoke({"stat": "goals", "limit": 50, **extra}))
    scored = {p["player_id"]: p["value"] for p in goals["leaders"]}
    out = ["Soccer %s season, %s: expected goals leaders" % (xg["season"], league or "Premier League"), ""]
    out.append("%-3s %-24s %-4s %5s %6s %6s %6s %s" % ("#", "Player", "Team", "Mins", "xG", "per90", "Goals", "Goals - xG"))
    for p in xg["leaders"]:
        g = scored.get(p["player_id"])
        gl = "%6d" % g if g is not None else "   n/a"
        diff = "%+.1f" % (g - p["value"]) if g is not None else "n/a"
        out.append("%-3d %-24s %-4s %5d %6.2f %6.2f %s %s" % (
            p["rank"], p["name"], p["team"], p["minutes"], p["value"], p["per90"], gl, diff))
    out += ["", xg.get("note", "")]
    return "\n".join(out).rstrip()


if __name__ == "__main__":
    league = sys.argv[sys.argv.index("--league") + 1] if "--league" in sys.argv else None
    print(run(league=league))
