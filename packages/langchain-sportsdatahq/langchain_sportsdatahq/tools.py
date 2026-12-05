"""One LangChain tool per curated SportsDataHQ endpoint."""
from __future__ import annotations

import json
from typing import Any, Dict, Optional, Type

from langchain_core.callbacks import CallbackManagerForToolRun
from langchain_core.tools import BaseTool
from pydantic import BaseModel, ConfigDict

DEFAULT_MAX_CHARS = 20000


class SportsDataHQTool(BaseTool):
    """Calls one SportsDataHQ tool for one sport and returns the JSON response as text.

    Build these through :class:`langchain_sportsdatahq.SportsDataHQToolkit` rather than directly.
    """

    model_config = ConfigDict(arbitrary_types_allowed=True)

    name: str
    description: str
    args_schema: Optional[Type[BaseModel]] = None
    sport: str
    api_tool: str
    client: Any
    max_chars: int = DEFAULT_MAX_CHARS

    def _run(self, run_manager: Optional[CallbackManagerForToolRun] = None, **kwargs: Any) -> str:
        args: Dict[str, Any] = {k: v for k, v in kwargs.items() if v is not None}
        data = self.client.sport(self.sport).call(self.api_tool, args)
        text = json.dumps(data, separators=(",", ":"), default=str)
        if self.max_chars and len(text) > self.max_chars:
            text = text[: self.max_chars] + '..."[truncated: narrow the arguments (a team, a date, a limit) for the rest]'
        return text
