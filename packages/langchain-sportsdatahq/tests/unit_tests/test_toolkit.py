import json

import pytest
from langchain_core.tools import BaseTool
from sportsdatahq import Client

from langchain_sportsdatahq import SPORTS, SportsDataHQToolkit, tool_names
from langchain_sportsdatahq._specs import SPECS


class FakeTransport:
    def __init__(self, body=None, status=200):
        self.calls = []
        self.body = body if body is not None else {"data": [{"id": 1}]}
        self.status = status

    def __call__(self, method, url, headers, body, timeout):
        self.calls.append((method, url, dict(headers), json.loads(body.decode())))
        return self.status, {"x-credits-used": "2", "x-credits-remaining": "498"}, json.dumps(self.body).encode()


def make(transport, **kw):
    client = Client(api_key="sk_sdhq_test", transport=transport)
    return SportsDataHQToolkit(client=client, **kw).get_tools()


def test_every_sport_has_six_to_ten_tools():
    assert len(SPORTS) == 9
    for sport, rows in SPECS.items():
        assert 6 <= len(rows) <= 10, sport


def test_tools_are_base_tools_with_unique_names():
    tools = make(FakeTransport())
    assert all(isinstance(t, BaseTool) for t in tools)
    names = [t.name for t in tools]
    assert len(names) == len(set(names)) == sum(len(r) for r in SPECS.values())
    assert names == tool_names()
    assert "nba_get_schedule" in names and "nhl_get_game_probabilities" in names


def test_sport_filter_and_unknown_sport():
    tools = make(FakeTransport(), sports=["nhl"])
    assert {t.name.split("_")[0] for t in tools} == {"nhl"}
    with pytest.raises(ValueError):
        make(FakeTransport(), sports=["curling"])


def test_schema_comes_from_spec_and_requires_args():
    tool = next(t for t in make(FakeTransport()) if t.name == "nhl_get_game_probabilities")
    schema = tool.args_schema.model_json_schema()
    assert "game_id" in schema["properties"] and schema["required"] == ["game_id"]
    assert "snapshot_type" in schema["properties"]


def test_invoke_routes_to_hub_and_drops_none():
    transport = FakeTransport()
    tool = next(t for t in make(transport) if t.name == "nba_get_schedule")
    out = tool.invoke({"days": 3})
    assert json.loads(out) == [{"id": 1}]
    method, url, headers, body = transport.calls[0]
    assert (method, url) == ("POST", "https://api.sportsdatahq.com/v1/nba/get_schedule")
    assert headers["x-api-key"] == "sk_sdhq_test"
    assert body == {"days": 3}


def test_invalid_args_rejected():
    tool = next(t for t in make(FakeTransport()) if t.name == "nhl_get_game_probabilities")
    with pytest.raises(Exception):
        tool.invoke({})
    with pytest.raises(Exception):
        tool.invoke({"game_id": "1", "snapshot_type": "midnight"})


def test_truncation():
    big = {"data": ["x" * 100] * 1000}
    tool = next(t for t in make(FakeTransport(big), max_chars=500) if t.name == "nba_get_schedule")
    assert "[truncated" in tool.invoke({})


def test_market_tools_are_labeled_and_no_betting_language():
    for tool in make(FakeTransport()):
        text = tool.description.lower()
        if any(w in tool.name for w in ("prop", "probab", "odds")):
            assert "market information" in text, tool.name
        assert "affiliate" not in text and "place a bet" not in text


def test_api_error_surfaces():
    from sportsdatahq._core import APIError

    tool = next(t for t in make(FakeTransport({"error": "bad"}, status=401)) if t.name == "nba_get_schedule")
    with pytest.raises(APIError):
        tool.invoke({})
