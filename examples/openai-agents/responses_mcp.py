"""The Responses API remote MCP tool: OpenAI's platform connects to the SportsDataHQ server for you.

The server accepts the key as a bearer token, which is what the tool's authorization field sends.
OpenAI does not store that value, so it goes on every request.

    pip install openai
    export SDHQ_API_KEY=sk_sdhq_...
    export OPENAI_API_KEY=...
    export OPENAI_MODEL=...   # any model that supports tools
    python responses_mcp.py
"""
import os

from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model=os.environ["OPENAI_MODEL"],
    tools=[
        {
            "type": "mcp",
            "server_label": "sportsdatahq",
            # A sport route imports that sport's tools directly; the root gives the four discovery tools.
            "server_url": "https://mcp.sportsdatahq.com/mcp/mlb",
            "authorization": os.environ["SDHQ_API_KEY"],
            "require_approval": "never",
            "allowed_tools": ["get_standings", "get_leaders", "search_players", "get_player"],
        }
    ],
    input="Who leads MLB in home runs this season, and with how many?",
)
print(response.output_text)
