"""LangChain integration for SportsDataHQ sports data."""
from importlib import metadata

from .toolkits import SPORTS, SportsDataHQToolkit, tool_names
from .tools import SportsDataHQTool

try:
    __version__ = metadata.version(__package__ or "langchain-sportsdatahq")
except metadata.PackageNotFoundError:  # pragma: no cover
    __version__ = ""

__all__ = ["SPORTS", "SportsDataHQToolkit", "SportsDataHQTool", "tool_names", "__version__"]
