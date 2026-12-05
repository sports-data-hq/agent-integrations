"""Smoke tests for the scripts in examples/: each runs against a fake HTTP transport, no network, no keys."""
import importlib.util
import json
from pathlib import Path

from sportsdatahq import Client

EXAMPLES = next(p for p in Path(__file__).resolve().parents if (p / "examples").is_dir()) / "examples"

TEAM = lambda n, abbrev, conf, rank, w, l: {  # noqa: E731
    "abbrev": abbrev, "display_name": n, "conference": conf, "conference_rank": rank, "wins": w, "losses": l,
    "home_wins": w // 2, "home_losses": 0, "away_wins": w - w // 2, "away_losses": l, "avg_margin": 5.5 - rank,
    "last10_wins": 6, "win_pct": w / (w + l)}

BODIES = {
    "nba/get_standings": {"season": 2027, "standings": [
        TEAM("Alpha City", "ALP", "Western", 1, 18, 5), TEAM("Beta Town", "BET", "Western", 2, 15, 8),
        TEAM("Gamma Bay", "GAM", "Eastern", 1, 17, 6), TEAM("Delta Dunes", "DEL", "Eastern", 2, 14, 9)]},
    "nba/get_schedule": {"games": [{"home": {"abbrev": "ALP"}, "away": {"abbrev": "BET"}, "starts_at": "2026-12-05T02:30:00.000Z"}]},
    "nfl/get_player_leaders": {"season": 2026, "leaders": [
        {"rank": 1, "name": "Test Passer", "team": "AAA", "games": 11, "value": 99.5}]},
    "nfl/get_standings": {"standings": [{"team": "AAA", "wins": 8, "losses": 3, "ties": 0}]},
    "nfl/get_schedule": {"upcoming_games": [{"away_team": "AAA", "home_team": "BBB", "week": 13, "gameday": "2026-12-06"}]},
    "soccer/get_leaders": {"season": 2026, "note": "xG note.", "leaders": [
        {"rank": 1, "player_id": "1", "name": "Test Striker", "team": "TST", "minutes": 900, "value": 6.0, "per90": 0.6}]},
    "soccer/get_schedule": {"games": [{"home": {"name": "Home FC"}, "away": {"name": "Away FC"}, "starts_at": "2026-12-05T12:30:00.000Z"}]},
    "mlb/get_schedule": {"games": []},
    "tennis/get_schedule": {"matches": []},
    "golf/get_schedule": {"tournaments": [{"name": "Test Open", "start_date": "2026-12-03", "end_date": "2026-12-06", "status": "live"}]},
    "mma/get_schedule": {"bouts": [{"fighter_a_name": "A Fighter", "fighter_b_name": "B Fighter", "event_name": "Test Card",
                                    "weight_class": "Lightweight", "card_segment": "main"}]},
    "cricket/get_schedule": {"matches": [{"team1": "Reds", "team2": "Blues", "league_name": "Test League", "match_type": "T20"}]},
}


class FakeTransport:
    def __init__(self):
        self.calls = []

    def __call__(self, method, url, headers, body, timeout):
        key = "/".join(url.rstrip("/").split("/")[-2:])
        self.calls.append((key, json.loads(body.decode())))
        return 200, {"x-credits-used": "2", "x-credits-remaining": "498"}, json.dumps({"data": BODIES[key]}).encode()


def load(name):
    spec = importlib.util.spec_from_file_location("example_" + name, EXAMPLES / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fake_client():
    transport = FakeTransport()
    return Client(api_key="sk_sdhq_test", transport=transport), transport


def test_nba_standings_qa():
    client, transport = fake_client()
    out = load("nba_standings_qa").run(client)
    assert "Alpha City" in out and "Western conference" in out and "Q: Best road record?" in out
    assert [c[0] for c in transport.calls] == ["nba/get_standings"]


def test_nfl_passing_epa_leaders():
    client, transport = fake_client()
    out = load("nfl_passing_epa_leaders").run(client)
    assert "Test Passer" in out and "8-3" in out
    assert sorted(c[0] for c in transport.calls) == ["nfl/get_player_leaders", "nfl/get_standings"]
    leaders_args = dict(transport.calls)["nfl/get_player_leaders"]
    assert leaders_args["stat"] == "passing_epa" and leaders_args["position"] == "QB"


def test_soccer_xg_leaders():
    client, transport = fake_client()
    out = load("soccer_xg_leaders").run(client)
    assert "Test Striker" in out and "xG note." in out
    assert [c[1]["stat"] for c in transport.calls] == ["xg", "goals"]


def test_multi_sport_digest():
    client, transport = fake_client()
    out = load("multi_sport_digest").run(client, days=2)
    assert "BET @ ALP" in out and "MLB: nothing scheduled" in out and "Test Open" in out
    assert "A Fighter v B Fighter" in out and "Reds v Blues" in out and "Home FC v Away FC" in out
    assert len(transport.calls) == 8 and dict(transport.calls)["nba/get_schedule"] == {"days": 2}


def test_readme_lists_every_tool_with_its_credit_cost():
    import runpy

    root = EXAMPLES.parent
    pkg = next(root.glob("langchain_sportsdatahq")) if (root / "langchain_sportsdatahq").is_dir() else root / "llama_index/tools/sportsdatahq"
    specs = runpy.run_path(str(pkg / "_specs.py"))["SPECS"]
    readme = (root / "README.md").read_text()
    total = sum(len(rows) for rows in specs.values())
    assert "%d tools." % total in readme
    for sport, rows in specs.items():
        for row in rows:
            assert "| `%s_%s` | %d |" % (sport, row["tool"], row["credits"]) in readme, (sport, row["tool"])
