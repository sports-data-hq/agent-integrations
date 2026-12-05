"""Multi-sport schedule digest: what is on in the next few days, across every sport you have a key for.

Run (SDHQ_API_KEY covers every sport; brand keys such as DUNKAPI_API_KEY cover their own):
    python multi_sport_digest.py [days]

A sport with no key is skipped with a note. Cost: 2 credits per sport (golf: 1), 15 in all.
"""
import json
import sys

from llama_index.tools.sportsdatahq import SportsDataHQToolSpec


def call(tool, args):
    """Call a LlamaIndex FunctionTool with a dict of arguments and return its text."""
    return tool.call(**args).content

SPORTS = ["nba", "nfl", "mlb", "soccer", "tennis", "golf", "mma", "cricket"]


def lines(sport: str, data: dict, limit: int = 4):
    if sport == "nba":
        rows = ["%s @ %s  %s" % (g["away"]["abbrev"], g["home"]["abbrev"], g["starts_at"][:16]) for g in data["games"]]
    elif sport == "nfl":
        rows = ["%s @ %s  week %s, %s" % (g["away_team"], g["home_team"], g["week"], g["gameday"]) for g in data["upcoming_games"]]
    elif sport == "mlb":
        rows = ["%s @ %s  %s" % (g["away"]["abbrev"], g["home"]["abbrev"], g["starts_at"][:16]) for g in data["games"]]
    elif sport == "soccer":
        rows = ["%s v %s  %s" % (g["home"]["name"], g["away"]["name"], g["starts_at"][:16]) for g in data["games"]]
    elif sport == "tennis":
        rows = ["%s" % (m.get("round") or m.get("tournament_id") or m) for m in data["matches"]]
    elif sport == "golf":
        rows = ["%s  %s to %s (%s)" % (t["name"], t["start_date"], t["end_date"], t["status"]) for t in data["tournaments"]]
    elif sport == "mma":
        rows = ["%s v %s  %s (%s)" % (b["fighter_a_name"], b["fighter_b_name"], b["event_name"], b["weight_class"]) for b in data["bouts"]
                if b.get("card_segment") == "main"] or ["%s v %s  %s" % (b["fighter_a_name"], b["fighter_b_name"], b["event_name"]) for b in data["bouts"]]
    else:
        rows = ["%s v %s  %s, %s" % (m["team1"], m["team2"], m["league_name"], m["match_type"]) for m in data["matches"]]
    extra = len(rows) - limit
    return rows[:limit] + (["... and %d more" % extra] if extra > 0 else [])


def run(client=None, days: int = 3) -> str:
    out = ["Schedule digest, next %d days" % days, ""]
    for sport in SPORTS:
        tool = next(t for t in SportsDataHQToolSpec(sports=[sport], client=client, max_chars=0).to_tool_list()
                    if t.metadata.name == sport + "_get_schedule")
        try:
            data = json.loads(call(tool, {} if sport == "golf" else {"days": days}))
        except Exception as exc:  # no key for this sport, or the API refused
            out.append("%s: skipped (%s)" % (sport.upper(), str(exc).splitlines()[0][:70]))
            continue
        rows = lines(sport, data)
        out.append("%s%s" % (sport.upper(), ": nothing scheduled" if not rows else ""))
        out += ["  " + r for r in rows]
    return "\n".join(out)


if __name__ == "__main__":
    print(run(days=int(sys.argv[1]) if len(sys.argv) > 1 else 3))
