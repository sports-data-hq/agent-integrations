"""Live smoke test. Spends a few credits. Run with: SDHQ_LIVE_KEY=... SDHQ_LIVE_SPORT=nhl pytest -m live"""
import os

import pytest

from llama_index.tools.sportsdatahq import SportsDataHQToolSpec

pytestmark = pytest.mark.live


@pytest.mark.skipif(not os.environ.get("SDHQ_LIVE_KEY"), reason="SDHQ_LIVE_KEY not set")
def test_live_call():
    sport = os.environ.get("SDHQ_LIVE_SPORT", "nhl")
    tools = {t.metadata.name: t for t in SportsDataHQToolSpec(sports=[sport], keys={sport: os.environ["SDHQ_LIVE_KEY"]}).to_tool_list()}
    out = tools[sport + "_search_players"].call(query="McDavid")
    assert "McDavid" in out.content
