# langchain-sportsdatahq

LangChain tools for [SportsDataHQ](https://sportsdatahq.com/): schedules, standings, game detail, player stats, player search, game probabilities and prop history for the NBA, NFL, NHL, MLB, soccer, tennis, golf, MMA and cricket. It exposes 8 to 9 curated tools per sport as LangChain `BaseTool`s with typed argument schemas taken from the API's OpenAPI documents.

Data only. Sportsbook prices, where a tool returns them, are market information. Nothing here picks a winner, sizes a stake or links to a sportsbook.

## Install

Until the package is on PyPI, install from source:

```bash
git clone https://github.com/sports-data-hq/agent-integrations
pip install ./agent-integrations/packages/langchain-sportsdatahq
```

```bash
pip install langchain-sportsdatahq   # coming soon: not on PyPI yet
```

Python 3.10 or newer. It depends on `langchain-core` and the `sportsdatahq` client.

## Authentication

Get a free key at <https://app.sportsdatahq.com/signup> and export it. One `sk_sdhq_` key works for every sport; a brand key works for its own sport.

```bash
export SDHQ_API_KEY="sk_sdhq_..."      # every sport
export DUNKAPI_API_KEY="..."            # or one brand key per sport
```

You can also pass `api_key=` or `keys={"nba": "..."}` to the toolkit. A sport's key is looked up the first time that sport's tool runs, so a missing NFL key never stops an NBA script.

| Sport | Brand | Env var | Docs |
| --- | --- | --- | --- |
| NHL | PuckAPI | `PUCKAPI_API_KEY` | <https://puckapi.com/docs> |
| NFL | EndzoneAPI | `ENDZONEAPI_API_KEY` | <https://endzoneapi.com/docs> |
| NBA | DunkAPI | `DUNKAPI_API_KEY` | <https://dunkapi.com/docs> |
| MLB | FastballAPI | `FASTBALLAPI_API_KEY` | <https://fastballapi.com/docs> |
| Soccer | StrikerAPI | `STRIKERAPI_API_KEY` | <https://strikerapi.com/docs> |
| Tennis | AcesAPI | `ACESAPI_API_KEY` | <https://acesapi.com/docs> |
| Golf | BirdieAPI | `BIRDIEAPI_API_KEY` | <https://birdieapi.com/docs> |
| MMA | FighterAPI | `FIGHTERAPI_API_KEY` | <https://fighterapi.com/docs> |
| Cricket | YorkerAPI | `YORKERAPI_API_KEY` | <https://yorkerapi.com/docs> |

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

Options: `SportsDataHQToolkit(sports=[...], api_key=..., keys={"nba": "..."}, client=..., max_chars=20000)`. Long results are cut at `max_chars` with a note telling the model to narrow its arguments.

## Tools and credit costs

Every tool description states its cost. Across the 76 tools: 1 credit for lookups and lists (10 tools), 2 for schedules and standings (27), 3 for one head-to-head tool (1), 5 for player stats, leaders and game probabilities (30), 10 for game detail and prop history (8). A free key includes 500 credits a month. The credit column in the table below is generated from the code (`scripts/readme_tables.py`).

76 tools. Names are `<sport>_<tool>`.

### NHL (PuckAPI, 9 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `nhl_get_schedule` | 2 | Upcoming games or events over the next N days |
| `nhl_get_games` | 5 | Past or future games with filters (team, date, season) |
| `nhl_get_standings` | 2 | League table or standings with records and form |
| `nhl_get_game_detail` | 10 | One game: both teams, box score, starters and market lines |
| `nhl_search_players` | 2 | Find a player id from a name |
| `nhl_get_player_stats` | 5 | One player's stats and recent lines |
| `nhl_get_goalie_stats` | 5 | Goalie leaderboard (save percentage, GAA, goals saved above expected) |
| `nhl_get_game_probabilities` | 5 | Market-implied probabilities for one game, averaged across books (information only) |
| `nhl_get_prop_history` | 10 | How a player did against his prop line, game by game (information only) |

### NFL (EndzoneAPI, 9 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `nfl_get_schedule` | 2 | Upcoming games or events over the next N days |
| `nfl_get_games` | 5 | Past or future games with filters (team, date, season) |
| `nfl_get_standings` | 2 | League table or standings with records and form |
| `nfl_get_game_detail` | 10 | One game: both teams, box score, starters and market lines |
| `nfl_search_players` | 2 | Find a player id from a name |
| `nfl_get_player_stats` | 5 | One player's stats and recent lines |
| `nfl_get_player_leaders` | 5 | Rank players on any weekly stat over a season |
| `nfl_get_game_probabilities` | 5 | Market-implied probabilities for one game, averaged across books (information only) |
| `nfl_get_prop_history` | 10 | How a player did against his prop line, game by game (information only) |

### NBA (DunkAPI, 9 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `nba_get_schedule` | 2 | Upcoming games or events over the next N days |
| `nba_list_games` | 2 | Past or future games with filters (team, date, season) |
| `nba_get_game` | 5 | One game: box score, lines and context |
| `nba_get_standings` | 2 | League table or standings with records and form |
| `nba_search_players` | 1 | Find a player id from a name |
| `nba_get_player` | 5 | One player: profile and season stats |
| `nba_get_leaders` | 5 | Season leaders in a stat |
| `nba_get_game_probabilities` | 5 | Market-implied probabilities for one game, averaged across books (information only) |
| `nba_get_prop_history` | 10 | How a player did against his prop line, game by game (information only) |

### MLB (FastballAPI, 8 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `mlb_get_schedule` | 2 | Upcoming games or events over the next N days |
| `mlb_get_games` | 2 | Past or future games with filters (team, date, season) |
| `mlb_get_game` | 5 | One game: box score, lines and context |
| `mlb_get_standings` | 2 | League table or standings with records and form |
| `mlb_search_players` | 1 | Find a player id from a name |
| `mlb_get_player` | 5 | One player: profile and season stats |
| `mlb_get_leaders` | 5 | Season leaders in a stat |
| `mlb_get_prop_history` | 10 | How a player did against his prop line, game by game (information only) |

### SOCCER (StrikerAPI, 9 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `soccer_get_schedule` | 2 | Upcoming games or events over the next N days |
| `soccer_list_games` | 2 | Past or future games with filters (team, date, season) |
| `soccer_get_game` | 5 | One game: box score, lines and context |
| `soccer_get_standings` | 2 | League table or standings with records and form |
| `soccer_search_players` | 1 | Find a player id from a name |
| `soccer_get_player` | 5 | One player: profile and season stats |
| `soccer_get_leaders` | 5 | Season leaders in a stat |
| `soccer_get_game_probabilities` | 5 | Market-implied probabilities for one game, averaged across books (information only) |
| `soccer_get_prop_history` | 10 | How a player did against his prop line, game by game (information only) |

### TENNIS (AcesAPI, 8 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `tennis_get_schedule` | 2 | Upcoming games or events over the next N days |
| `tennis_get_matches` | 2 | Matches with filters (date, round, season) |
| `tennis_get_match` | 2 | One match in detail |
| `tennis_get_rankings` | 2 | Weekly rankings list or one player's ranking history |
| `tennis_search_players` | 1 | Find a player id from a name |
| `tennis_get_player` | 5 | One player: profile and season stats |
| `tennis_get_head_to_head` | 3 | Two players' head-to-head record |
| `tennis_get_ratings` | 2 | Our Elo ratings, best first |

### GOLF (BirdieAPI, 8 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `golf_get_schedule` | 1 | Upcoming games or events over the next N days |
| `golf_list_tournaments` | 1 | A season's tournaments, winners and courses |
| `golf_get_leaderboard` | 2 | A tournament's full results |
| `golf_search_players` | 1 | Find a player id from a name |
| `golf_get_player` | 5 | One player: profile and season stats |
| `golf_get_player_stats` | 5 | One player's stats and recent lines |
| `golf_get_ratings` | 2 | Our Elo ratings, best first |
| `golf_get_leaders` | 5 | Season leaders in a stat |

### MMA (FighterAPI, 8 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `mma_get_schedule` | 2 | Upcoming games or events over the next N days |
| `mma_list_events` | 1 | Fight cards by date or season |
| `mma_get_event` | 2 | One card and its results |
| `mma_get_fight` | 5 | One fight: stat sheets, rounds, ratings |
| `mma_search_fighters` | 1 | Find a fighter id from a name |
| `mma_get_fighter` | 5 | One fighter: profile, record by method, career rates |
| `mma_get_leaders` | 5 | Season leaders in a stat |
| `mma_get_ratings` | 2 | Our Elo ratings, best first |

### CRICKET (YorkerAPI, 8 tools)

| Tool | Credits | What it does |
| --- | --- | --- |
| `cricket_get_schedule` | 2 | Upcoming games or events over the next N days |
| `cricket_get_matches` | 2 | Matches with filters (date, round, season) |
| `cricket_get_match` | 5 | One match in detail |
| `cricket_search_players` | 1 | Find a player id from a name |
| `cricket_get_player` | 5 | One player: profile and season stats |
| `cricket_get_player_stats` | 5 | One player's stats and recent lines |
| `cricket_get_leaders` | 5 | Season leaders in a stat |
| `cricket_get_win_probability` | 10 | Win probability for a match |

## Examples

Runnable scripts in [`examples/`](examples). The scripts call the tools directly, so they run without an LLM key and the output is the real tool result, formatted. `nba_standings_qa.py` also takes `--agent MODEL` to hand the same tool to a LangChain agent; that path needs an LLM key and was not part of the recorded runs.

### NBA standings Q&A

`examples/nba_standings_qa.py` calls `nba_get_standings` (2 credits). Needs `DUNKAPI_API_KEY`.

```bash
python examples/nba_standings_qa.py
```

Output from a real run (5 December 2026):

```text
NBA standings, season 2027 (30 teams)

Western conference, top 5
   1. San Antonio Spurs        18-5   margin +10.5  last 10: 7-3
   2. Houston Rockets          17-5   margin  +9.2  last 10: 8-2
   3. Los Angeles Lakers       17-5   margin  +5.7  last 10: 7-3
   4. Minnesota Timberwolves   17-6   margin  +9.7  last 10: 8-2
   5. Portland Trail Blazers   15-7   margin  +6.4  last 10: 6-4

Eastern conference, top 5
   1. Philadelphia 76ers       18-6   margin  +1.6  last 10: 7-3
   2. Miami Heat               14-7   margin  +1.4  last 10: 9-1
   3. Detroit Pistons          14-7   margin  +5.9  last 10: 6-4
   4. Atlanta Hawks            14-8   margin  +3.4  last 10: 7-3
   5. Boston Celtics           14-8   margin  +8.1  last 10: 4-6

Q: Who has the best scoring margin?   A: San Antonio Spurs (+10.5 per game)
Q: Who is hottest over the last 10?   A: Miami Heat (9-1)
Q: Best road record?                  A: San Antonio Spurs (8-2 away)
```

### NFL passing EPA leaders with team record

`examples/nfl_passing_epa_leaders.py` calls `nfl_get_player_leaders` + `nfl_get_standings` (7 credits). Needs `ENDZONEAPI_API_KEY`.

```bash
python examples/nfl_passing_epa_leaders.py
```

Output from a real run (5 December 2026):

```text
NFL 2026 season: passing EPA leaders (QBs, regular season)

#   Player               Team Games       EPA  Team record
1   Joe Burrow           CIN     11     102.3  8-3
2   Brock Purdy          SF      10     100.1  10-1
3   Dak Prescott         DAL     12      88.7  5-7
4   Jared Goff           DET     11      75.8  8-3
5   Trevor Lawrence      JAX     11      75.0  8-3
6   Patrick Mahomes      KC      12      74.1  9-3
7   C.J. Stroud          HOU     11      51.9  5-6
8   Kirk Cousins         MIN     12      51.3  8-3
```

### Soccer xG leaders versus goals scored

`examples/soccer_xg_leaders.py` calls `soccer_get_leaders` twice (10 credits). Needs `STRIKERAPI_API_KEY`.

```bash
python examples/soccer_xg_leaders.py
```

Output from a real run (5 December 2026):

```text
Soccer 2026 season, Premier League: expected goals leaders

#   Player                   Team  Mins     xG  per90  Goals Goals - xG
1   Thierno Barry            EVE   1096   7.85   0.64      6 -1.8
2   Erling Haaland           MNC   1160   7.67   0.60     11 +3.3
3   Alexander Isak           LIV   1016   6.11   0.54      7 +0.9
4   Dominic Calvert-Lewin    LEE   1123   5.66   0.45      5 -0.7
5   Evanilson                BOU   1097   4.37   0.36      6 +1.6
6   Enzo Le Fée              SUN   1027   4.18   0.37      3 -1.2
7   Bruno Fernandes          MAN   1080   4.10   0.34      4 -0.1
8   Oliver McBurnie          HUL   1152   4.00   0.31      6 +2.0

xG covers located shots (from 2012-13; MLS 2008-09 and from 2012).
```

### Multi-sport schedule digest

`examples/multi_sport_digest.py` calls `<sport>_get_schedule` for eight sports (15 credits). Needs `SDHQ_API_KEY, or the brand keys for the sports you want`.

```bash
python examples/multi_sport_digest.py
```

Output from a real run (5 December 2026):

```text
Schedule digest, next 3 days

NBA
  SA @ DAL  2026-12-05T02:30
  BOS @ DET  2026-12-06T00:30
  MEM @ POR  2026-12-06T03:00
  PHX @ HOU  2026-12-06T20:30
  ... and 12 more
NFL
  WAS @ TEN  week 13, 2026-12-06
  JAX @ CHI  week 13, 2026-12-06
  CIN @ CLE  week 13, 2026-12-06
  GB @ NO  week 13, 2026-12-06
  ... and 9 more
MLB: nothing scheduled
SOCCER
  Chelsea v Liverpool  2026-12-05T12:30
  Manchester United v Coventry City  2026-12-05T15:00
  Leeds United v Ipswich Town  2026-12-05T15:00
  Aston Villa v Crystal Palace  2026-12-05T15:00
  ... and 6 more
TENNIS: nothing scheduled
GOLF
  Hero World Challenge  2026-12-03 to 2026-12-06 (live)
  PGA TOUR Q-School presented by Korn Ferry  2026-12-10 to 2026-12-13 (scheduled)
MMA
  Israel Adesanya v Roman Kopylov  UFC Fight Night: Adesanya vs Kopylov (Middleweight)
  Ian Machado Garry v Yaroslav Amosov  UFC Fight Night: Adesanya vs Kopylov (Welterweight)
  Luke Riley v Gabriel Santos  UFC Fight Night: Adesanya vs Kopylov (Featherweight)
  Levan Chokheli v Islam Dulatov  UFC Fight Night: Adesanya vs Kopylov (Welterweight)
  ... and 2 more
CRICKET
  New South Wales v Western Australia  Sheffield Shield, Test
  Victoria v Queensland  Sheffield Shield, Test
  South Australia v Tasmania  Sheffield Shield, Test
  Colts Cricket Club v Nugegoda Sports Welfare Club  Major League 4-day Tournament 2026/27, Test
  ... and 74 more
```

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
pytest                                    # unit and example smoke tests, no network
SDHQ_LIVE_KEY=... SDHQ_LIVE_SPORT=nhl pytest -m live   # one real call
python -m build
```

The curated tool specs in `langchain_sportsdatahq/_specs.py` are built from the OpenAPI documents by `scripts/build_tool_specs.py` at the repository root.

## Docs

Each brand's API reference lives at `https://<brand>.com/docs` (links in the Authentication table). General docs: <https://sportsdatahq.com/docs>.

## License

MIT
