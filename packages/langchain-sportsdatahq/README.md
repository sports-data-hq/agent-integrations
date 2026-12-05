# langchain-sportsdatahq

LangChain tools for [SportsDataHQ](https://sportsdatahq.com/): schedules, standings, game detail, player stats, player search, game probabilities and prop history for the NBA, NFL, NHL, MLB, soccer, tennis, golf, MMA and cricket. It exposes 8 to 9 curated tools per sport as LangChain `BaseTool`s with typed argument schemas taken from the API's OpenAPI documents.

Data only. Sportsbook prices, where a tool returns them, are market information. Nothing here picks a winner, sizes a stake or links to a sportsbook.

## Install

```bash
pip install langchain-sportsdatahq
```

## Credentials

Get a free key at <https://app.sportsdatahq.com/signup> and export it. One `sk_sdhq_` key works for every sport; a brand key (for example `DUNKAPI_API_KEY`) works for its own sport.

```bash
export SDHQ_API_KEY="sk_sdhq_..."
```

## Use

```python
from langchain_sportsdatahq import SportsDataHQToolkit

toolkit = SportsDataHQToolkit(sports=["nba", "nhl"])
tools = toolkit.get_tools()
print([t.name for t in tools][:3])  # ['nba_get_schedule', 'nba_list_games', 'nba_get_game']

schedule = next(t for t in tools if t.name == "nba_get_schedule")
print(schedule.invoke({"days": 3}))
```

With an agent:

```python
from langchain.agents import create_agent  # or langgraph.prebuilt.create_react_agent

agent = create_agent("openai:gpt-4.1", tools)
agent.invoke({"messages": [{"role": "user", "content": "Who plays in the NBA tonight?"}]})
```

Tool names are `<sport>_<api tool>`. Each call costs the credits listed in the tool description; a free key includes 500 credits a month.

| Sport | Tools |
| --- | --- |
| nhl | get_schedule, get_games, get_standings, get_game_detail, search_players, get_player_stats, get_goalie_stats, get_game_probabilities, get_prop_history |
| nfl | get_schedule, get_games, get_standings, get_game_detail, search_players, get_player_stats, get_player_leaders, get_game_probabilities, get_prop_history |
| nba | get_schedule, list_games, get_game, get_standings, search_players, get_player, get_leaders, get_game_probabilities, get_prop_history |
| mlb | get_schedule, get_games, get_game, get_standings, search_players, get_player, get_leaders, get_prop_history |
| soccer | get_schedule, list_games, get_game, get_standings, search_players, get_player, get_leaders, get_game_probabilities, get_prop_history |
| tennis | get_schedule, get_matches, get_match, get_rankings, search_players, get_player, get_head_to_head, get_ratings |
| golf | get_schedule, list_tournaments, get_leaderboard, search_players, get_player, get_player_stats, get_ratings, get_leaders |
| mma | get_schedule, list_events, get_event, get_fight, search_fighters, get_fighter, get_leaders, get_ratings |
| cricket | get_schedule, get_matches, get_match, search_players, get_player, get_player_stats, get_leaders, get_win_probability |

Options: `SportsDataHQToolkit(sports=[...], api_key=..., keys={"nba": "..."}, client=..., max_chars=20000)`. Long results are cut at `max_chars` with a note telling the model to narrow its arguments.

## Alternative: the hosted MCP servers

Every API also runs a hosted MCP server (all of its tools, not just the curated set). With `langchain-mcp-adapters`:

```bash
pip install "langchain-sportsdatahq[mcp]"
```

```python
import asyncio, os
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "dunkapi": {
        "transport": "streamable_http",
        "url": "https://mcp.dunkapi.com/mcp",
        "headers": {"x-api-key": os.environ["DUNKAPI_API_KEY"]},
    },
})
tools = asyncio.run(client.get_tools())
```

Hosts: `mcp.puckapi.com` (NHL), `mcp.endzoneapi.com` (NFL), `mcp.dunkapi.com` (NBA), `mcp.fastballapi.com` (MLB), `mcp.strikerapi.com` (soccer), `mcp.acesapi.com` (tennis), `mcp.birdieapi.com` (golf), `mcp.fighterapi.com` (MMA), `mcp.yorkerapi.com` (cricket).

## Develop

```bash
pip install -e ".[test]"
pytest                                    # unit tests, no network
SDHQ_LIVE_KEY=... SDHQ_LIVE_SPORT=nhl pytest -m live   # one real call
python -m build
```

The curated tool specs in `langchain_sportsdatahq/_specs.py` are built from the OpenAPI documents by `scripts/build_tool_specs.py` at the repository root.

## License

MIT
