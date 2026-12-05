"""The SportsDataHQ toolkit."""
from __future__ import annotations

from typing import Any, Iterable, List, Optional

from langchain_core.tools import BaseTool, BaseToolkit
from pydantic import ConfigDict, Field
from sportsdatahq import Client

from ._schema import build_args_model
from ._specs import SPECS
from .tools import DEFAULT_MAX_CHARS, SportsDataHQTool

SPORTS = tuple(SPECS)

_NOTE = " Sportsbook prices are market information only; never work out a stake or recommend a bet."


def tool_names(sports: Optional[Iterable[str]] = None) -> List[str]:
    """Names of the tools the toolkit exposes, such as ``nba_get_schedule``."""
    chosen = list(sports) if sports else list(SPECS)
    return ["%s_%s" % (s, row["tool"]) for s in chosen for row in SPECS[s]]


class SportsDataHQToolkit(BaseToolkit):
    """Tools for SportsDataHQ sports data: schedules, standings, game and player stats, game
    probabilities and prop history, for nine sports.

    Setup:
        Get a key at https://app.sportsdatahq.com/signup and set ``SDHQ_API_KEY`` (one key for every
        sport), or a brand key such as ``DUNKAPI_API_KEY`` for one sport.

    Instantiate:
        .. code-block:: python

            from langchain_sportsdatahq import SportsDataHQToolkit

            toolkit = SportsDataHQToolkit(sports=["nba", "nhl"])
            tools = toolkit.get_tools()

    Args:
        sports: Sports to expose (default all nine: nba, nfl, nhl, mlb, soccer, tennis, golf, mma, cricket).
        api_key: One SportsDataHQ key (``sk_sdhq_...``) used for every sport.
        keys: Brand keys by sport, for example ``{"nba": "sk_live_..."}``.
        client: A ready ``sportsdatahq.Client``; overrides ``api_key`` and ``keys``.
        max_chars: Longest tool result returned to the model, in characters.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)

    sports: Optional[List[str]] = None
    api_key: Optional[str] = Field(default=None, repr=False)
    keys: Optional[dict] = Field(default=None, repr=False)
    client: Optional[Any] = None
    max_chars: int = DEFAULT_MAX_CHARS

    def get_tools(self) -> List[BaseTool]:
        client = self.client or Client(api_key=self.api_key, keys=self.keys)
        chosen = self.sports or list(SPECS)
        unknown = [s for s in chosen if s not in SPECS]
        if unknown:
            raise ValueError("Unknown sport %s. One of: %s" % (", ".join(unknown), ", ".join(SPECS)))
        tools: List[BaseTool] = []
        for sport in chosen:
            for row in SPECS[sport]:
                name = "%s_%s" % (sport, row["tool"])
                description = "[%s] %s" % (sport.upper(), row["description"])
                if any(w in row["tool"] for w in ("odds", "prop", "probab")) and "market information" not in description:
                    description += _NOTE
                tools.append(
                    SportsDataHQTool(
                        name=name,
                        description=description,
                        args_schema=build_args_model(name + "_args", row["properties"], row["required"]),
                        sport=sport,
                        api_tool=row["tool"],
                        client=client,
                        max_chars=self.max_chars,
                    )
                )
        return tools
