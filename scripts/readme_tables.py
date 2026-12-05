#!/usr/bin/env python3
"""Print the tool table used in both package READMEs, generated from the curated specs.

    python3 scripts/readme_tables.py            # markdown on stdout

The tests in each package fail if a README is missing a tool or lists the wrong credit cost.
"""
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPECS = runpy.run_path(str(ROOT / "packages/langchain-sportsdatahq/langchain_sportsdatahq/_specs.py"))["SPECS"]

BRANDS = {
    "nhl": ("PuckAPI", "puckapi.com"), "nfl": ("EndzoneAPI", "endzoneapi.com"), "nba": ("DunkAPI", "dunkapi.com"),
    "mlb": ("FastballAPI", "fastballapi.com"), "soccer": ("StrikerAPI", "strikerapi.com"),
    "tennis": ("AcesAPI", "acesapi.com"), "golf": ("BirdieAPI", "birdieapi.com"),
    "mma": ("FighterAPI", "fighterapi.com"), "cricket": ("YorkerAPI", "yorkerapi.com"),
}


BLURBS = {
    "get_schedule": "Upcoming games or events over the next N days",
    "get_games": "Past or future games with filters (team, date, season)",
    "list_games": "Past or future games with filters (team, date, season)",
    "get_game": "One game: box score, lines and context",
    "get_game_detail": "One game: both teams, box score, starters and market lines",
    "get_standings": "League table or standings with records and form",
    "search_players": "Find a player id from a name",
    "search_fighters": "Find a fighter id from a name",
    "get_player": "One player: profile and season stats",
    "get_player_stats": "One player's stats and recent lines",
    "get_goalie_stats": "Goalie leaderboard (save percentage, GAA, goals saved above expected)",
    "get_player_leaders": "Rank players on any weekly stat over a season",
    "get_leaders": "Season leaders in a stat",
    "get_game_probabilities": "Market-implied probabilities for one game, averaged across books (information only)",
    "get_prop_history": "How a player did against his prop line, game by game (information only)",
    "get_win_probability": "Win probability for a match",
    "get_matches": "Matches with filters (date, round, season)",
    "get_match": "One match in detail",
    "get_rankings": "Weekly rankings list or one player's ranking history",
    "get_ratings": "Our Elo ratings, best first",
    "get_head_to_head": "Two players' head-to-head record",
    "list_tournaments": "A season's tournaments, winners and courses",
    "get_leaderboard": "A tournament's full results",
    "list_events": "Fight cards by date or season",
    "get_event": "One card and its results",
    "get_fight": "One fight: stat sheets, rounds, ratings",
    "get_fighter": "One fighter: profile, record by method, career rates",
}


def blurb(tool: str) -> str:
    return BLURBS[tool]


def main() -> None:
    total = sum(len(v) for v in SPECS.values())
    print("%d tools. Names are `<sport>_<tool>`.\n" % total)
    for sport, rows in SPECS.items():
        brand, host = BRANDS[sport]
        print("### %s (%s, %d tools)\n" % (sport.upper(), brand, len(rows)))
        print("| Tool | Credits | What it does |\n| --- | --- | --- |")
        for r in rows:
            print("| `%s_%s` | %d | %s |" % (sport, r["tool"], r["credits"], blurb(r["tool"])))
        print()


if __name__ == "__main__":
    sys.exit(main())
