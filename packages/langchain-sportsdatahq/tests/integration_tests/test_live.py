"""Live smoke test. Spends a few credits. Run with: SDHQ_LIVE_KEY=... SDHQ_LIVE_SPORT=nhl pytest -m live"""
import os

import pytest

from langchain_sportsdatahq import SportsDataHQToolkit

pytestmark = pytest.mark.live


@pytest.mark.skipif(not os.environ.get("SDHQ_LIVE_KEY"), reason="SDHQ_LIVE_KEY not set")
def test_live_call():
    sport = os.environ.get("SDHQ_LIVE_SPORT", "nhl")
    tools = SportsDataHQToolkit(sports=[sport], keys={sport: os.environ["SDHQ_LIVE_KEY"]}).get_tools()
    tool = next(t for t in tools if t.name.endswith("search_players"))
    out = tool.invoke({"query": "a"} if sport in ("nhl", "nfl") else {"name": "a"})
    assert out.startswith("{") or out.startswith("[")
