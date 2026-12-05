import json

import pytest
from llama_index.core.tools.tool_spec.base import BaseToolSpec
from sportsdatahq import Client

from llama_index.tools.sportsdatahq import SPORTS, SportsDataHQToolSpec
from llama_index.tools.sportsdatahq._specs import SPECS


class FakeTransport:
    def __init__(self, body=None, status=200):
        self.calls = []
        self.body = body if body is not None else {"data": [{"id": 1}]}
        self.status = status

    def __call__(self, method, url, headers, body, timeout):
        self.calls.append((method, url, dict(headers), json.loads(body.decode())))
        return self.status, {"x-credits-used": "2"}, json.dumps(self.body).encode()


def spec(transport, **kw):
    return SportsDataHQToolSpec(client=Client(api_key="sk_sdhq_test", transport=transport), **kw)


def test_is_base_tool_spec_and_counts():
    s = spec(FakeTransport())
    assert isinstance(s, BaseToolSpec)
    assert len(SPORTS) == 9
    for rows in SPECS.values():
        assert 6 <= len(rows) <= 10
    assert len(s.to_tool_list()) == sum(len(r) for r in SPECS.values())


def test_sport_filter_and_unknown():
    tools = spec(FakeTransport(), sports=["nhl"]).to_tool_list()
    assert {t.metadata.name.split("_")[0] for t in tools} == {"nhl"}
    with pytest.raises(ValueError):
        spec(FakeTransport(), sports=["curling"])


def test_schema_and_call():
    transport = FakeTransport()
    tools = {t.metadata.name: t for t in spec(transport).to_tool_list()}
    tool = tools["nhl_get_game_probabilities"]
    schema = tool.metadata.fn_schema.model_json_schema()
    assert schema["required"] == ["game_id"]
    out = tool.call(game_id="2024020001")
    assert json.loads(out.content) == [{"id": 1}]
    method, url, headers, body = transport.calls[0]
    assert (method, url) == ("POST", "https://api.sportsdatahq.com/v1/nhl/get_game_probabilities")
    assert headers["x-api-key"] == "sk_sdhq_test" and body == {"game_id": "2024020001"}


def test_truncation_and_labels():
    big = {"data": ["x" * 100] * 1000}
    s = spec(FakeTransport(big), max_chars=400)
    tools = {t.metadata.name: t for t in s.to_tool_list()}
    assert "[truncated" in tools["nba_get_schedule"].call().content
    for name, tool in tools.items():
        if any(w in name for w in ("prop", "probab", "odds")):
            assert "market information" in tool.metadata.description.lower(), name


def test_api_error_surfaces():
    from sportsdatahq._core import AuthError

    tools = {t.metadata.name: t for t in spec(FakeTransport({"error": "bad"}, 401)).to_tool_list()}
    with pytest.raises(AuthError):
        tools["nba_get_schedule"].call()
