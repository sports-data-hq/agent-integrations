# LlamaIndex Tools Integration: SportsDataHQ

A `BaseToolSpec` that gives LlamaIndex agents [SportsDataHQ](https://sportsdatahq.com/) sports data: schedules, standings, game detail, player stats, player search, game probabilities and prop history for the NBA, NFL, NHL, MLB, soccer, tennis, golf, MMA and cricket. 8 to 9 curated tools per sport, with argument schemas built from the API's OpenAPI documents.

Data only. Sportsbook prices, where a tool returns them, are market information. Nothing here picks a winner, sizes a stake or links to a sportsbook.

## Install

```bash
pip install llama-index-tools-sportsdatahq
export SDHQ_API_KEY="sk_sdhq_..."   # free key: https://app.sportsdatahq.com/signup
```

One `sk_sdhq_` key works for every sport. A brand key (for example `DUNKAPI_API_KEY`) works for its own sport.

## Use

```python
from llama_index.tools.sportsdatahq import SportsDataHQToolSpec
from llama_index.core.agent.workflow import FunctionAgent
from llama_index.llms.openai import OpenAI

tool_spec = SportsDataHQToolSpec(sports=["nba", "nhl"])
tools = tool_spec.to_tool_list()

agent = FunctionAgent(tools=tools, llm=OpenAI(model="gpt-4.1"))
print(await agent.run("What NBA games are on in the next two days?"))
```

Tool names are `<sport>_<api tool>` (`nba_get_schedule`, `nhl_get_game_probabilities`, `soccer_get_standings`). Each call costs the credits in the tool description; a free key includes 500 credits a month.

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

Options: `SportsDataHQToolSpec(sports=[...], api_key=..., keys={"nba": "..."}, client=..., max_chars=20000)`.

## Hosted MCP servers

Every API also runs a hosted MCP server with all of its tools (`https://mcp.dunkapi.com/mcp` for the NBA, and so on). Use `llama-index-tools-mcp`:

```python
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

client = BasicMCPClient("https://mcp.dunkapi.com/mcp", headers={"x-api-key": "YOUR_DUNKAPI_KEY"})
tools = await McpToolSpec(client=client).to_tool_list_async()
```

## Develop

```bash
pip install -e ".[test]"
pytest
python -m build
```

## License

MIT
