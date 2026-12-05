#!/usr/bin/env python3
"""Build the curated tool specs shipped inside both integration packages.

Reads the nine brand OpenAPI specs (the same cached files the Python clients are generated from)
and writes one data module per package. Re-run it when a tool changes:

    python3 scripts/build_tool_specs.py /path/to/packages/python/specs
"""
from __future__ import annotations

import json
import pprint
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# sport -> the brand tool names that make the curated set.
CURATED = {
    "nhl": ["get_schedule", "get_games", "get_standings", "get_game_detail", "search_players", "get_player_stats",
            "get_goalie_stats", "get_game_probabilities", "get_prop_history"],
    "nfl": ["get_schedule", "get_games", "get_standings", "get_game_detail", "search_players", "get_player_stats",
            "get_player_leaders", "get_game_probabilities", "get_prop_history"],
    "nba": ["get_schedule", "list_games", "get_game", "get_standings", "search_players", "get_player", "get_leaders",
            "get_game_probabilities", "get_prop_history"],
    "mlb": ["get_schedule", "get_games", "get_game", "get_standings", "search_players", "get_player", "get_leaders",
            "get_prop_history"],
    "soccer": ["get_schedule", "list_games", "get_game", "get_standings", "search_players", "get_player",
               "get_leaders", "get_game_probabilities", "get_prop_history"],
    "tennis": ["get_schedule", "get_matches", "get_match", "get_rankings", "search_players", "get_player",
               "get_head_to_head", "get_ratings"],
    "golf": ["get_schedule", "list_tournaments", "get_leaderboard", "search_players", "get_player",
             "get_player_stats", "get_ratings", "get_leaders"],
    "mma": ["get_schedule", "list_events", "get_event", "get_fight", "search_fighters", "get_fighter", "get_leaders",
            "get_ratings"],
    "cricket": ["get_schedule", "get_matches", "get_match", "search_players", "get_player", "get_player_stats",
                "get_leaders", "get_win_probability"],
}
BRAND_SPEC = {"nhl": "puckapi", "nfl": "endzoneapi", "nba": "dunkapi", "mlb": "fastballapi", "soccer": "strikerapi",
              "tennis": "acesapi", "golf": "birdieapi", "mma": "fighterapi", "cricket": "yorkerapi"}

HEADER = '"""Tool specs built from the SportsDataHQ OpenAPI documents by scripts/build_tool_specs.py. Do not edit by hand."""\n'


def build(specs_dir: Path) -> dict:
    out = {}
    for sport, tools in CURATED.items():
        spec = json.loads((specs_dir / (BRAND_SPEC[sport] + ".json")).read_text())
        rows = []
        for tool in tools:
            op = spec["paths"]["/v1/" + tool]["post"]
            schema = op["requestBody"]["content"]["application/json"]["schema"]
            rows.append({
                "tool": tool,
                "description": " ".join(op["description"].split()),
                "credits": op.get("x-credits"),
                "properties": schema.get("properties", {}),
                "required": schema.get("required", []),
            })
        out[sport] = rows
    return out


def main() -> None:
    specs_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "puckapi/packages/python/specs"
    data = build(specs_dir)
    body = HEADER + "from typing import Any, Dict, List\n\nSPECS: Dict[str, List[Dict[str, Any]]] = " + pprint.pformat(data, width=110, sort_dicts=False) + "\n"
    for target in (ROOT / "packages/langchain-sportsdatahq/langchain_sportsdatahq/_specs.py",
                   ROOT / "packages/llama-index-tools-sportsdatahq/llama_index/tools/sportsdatahq/_specs.py"):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(body)
        print("wrote", target.relative_to(ROOT))


if __name__ == "__main__":
    main()
