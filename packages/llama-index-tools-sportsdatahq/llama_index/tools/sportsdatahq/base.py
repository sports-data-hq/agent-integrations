"""SportsDataHQ tool spec for LlamaIndex agents."""
from __future__ import annotations

import json
from typing import Any, Callable, Dict, Iterable, List, Optional, Type

from llama_index.core.tools.tool_spec.base import BaseToolSpec
from llama_index.core.tools.types import ToolMetadata
from pydantic import BaseModel
from sportsdatahq import Client

from ._schema import build_args_model
from ._specs import SPECS

SPORTS = tuple(SPECS)
DEFAULT_MAX_CHARS = 20000
_NOTE = " Sportsbook prices are market information only; never work out a stake or recommend a bet."


class SportsDataHQToolSpec(BaseToolSpec):
    """Sports data tools: schedules, standings, game and player stats, game probabilities and prop history.

    Each curated endpoint becomes one function tool named ``<sport>_<api tool>``, for example
    ``nba_get_schedule``. Get a key at https://app.sportsdatahq.com/signup and set ``SDHQ_API_KEY``
    (one key for every sport) or a brand key such as ``DUNKAPI_API_KEY``.

    Args:
        sports: Sports to expose (default all nine: nba, nfl, nhl, mlb, soccer, tennis, golf, mma, cricket).
        api_key: One SportsDataHQ key (``sk_sdhq_...``) used for every sport.
        keys: Brand keys by sport, for example ``{"nba": "sk_live_..."}``.
        client: A ready ``sportsdatahq.Client``; overrides ``api_key`` and ``keys``.
        max_chars: Longest tool result returned to the model, in characters.
    """

    spec_functions: List[Any] = []

    def __init__(
        self,
        sports: Optional[Iterable[str]] = None,
        api_key: Optional[str] = None,
        keys: Optional[Dict[str, str]] = None,
        client: Optional[Any] = None,
        max_chars: int = DEFAULT_MAX_CHARS,
    ) -> None:
        chosen = list(sports) if sports else list(SPECS)
        unknown = [s for s in chosen if s not in SPECS]
        if unknown:
            raise ValueError("Unknown sport %s. One of: %s" % (", ".join(unknown), ", ".join(SPECS)))
        self.client = client or Client(api_key=api_key, keys=keys)
        self.max_chars = max_chars
        self._meta: Dict[str, ToolMetadata] = {}
        names: List[str] = []
        for sport in chosen:
            for row in SPECS[sport]:
                name = "%s_%s" % (sport, row["tool"])
                description = "[%s] %s" % (sport.upper(), row["description"])
                if any(w in row["tool"] for w in ("odds", "prop", "probab")) and "market information" not in description:
                    description += _NOTE
                schema: Type[BaseModel] = build_args_model(name + "_args", row["properties"], row["required"])
                self._meta[name] = ToolMetadata(name=name, description=description, fn_schema=schema)
                setattr(self, name, self._make(sport, row["tool"], name, description))
                names.append(name)
        self.spec_functions = names

    def _make(self, sport: str, api_tool: str, name: str, description: str) -> Callable[..., str]:
        def call(**kwargs: Any) -> str:
            args = {k: v for k, v in kwargs.items() if v is not None}
            data = self.client.sport(sport).call(api_tool, args)
            text = json.dumps(data, separators=(",", ":"), default=str)
            if self.max_chars and len(text) > self.max_chars:
                text = text[: self.max_chars] + '..."[truncated: narrow the arguments (a team, a date, a limit) for the rest]'
            return text

        call.__name__ = name
        call.__doc__ = description
        return call

    def get_metadata_from_fn_name(self, fn_name: str, spec_functions: Optional[List[Any]] = None) -> Optional[ToolMetadata]:
        return self._meta.get(fn_name)

    def get_fn_schema_from_fn_name(self, fn_name: str, spec_functions: Optional[List[Any]] = None) -> Optional[Type[BaseModel]]:
        meta = self._meta.get(fn_name)
        return meta.fn_schema if meta else None
