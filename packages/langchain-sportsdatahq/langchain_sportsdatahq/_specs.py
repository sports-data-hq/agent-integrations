"""Tool specs built from the SportsDataHQ OpenAPI documents by scripts/build_tool_specs.py. Do not edit by hand."""
from typing import Any, Dict, List

SPECS: Dict[str, List[Dict[str, Any]]] = {'nhl': [{'tool': 'get_schedule',
          'description': 'Use when checking what games are coming up. Returns only unplayed future games for '
                         'the next N days (default 7). For past games, use get_games instead. Costs 2 '
                         'credits.',
          'credits': 2,
          'properties': {'team': {'description': 'Team abbreviation to filter', 'type': 'string'},
                         'days': {'description': 'Number of days ahead to look (default 7)',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 30},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': []},
         {'tool': 'get_games',
          'description': 'Use when querying past or future games with filters. Returns scores, teams, venue, '
                         'and game metadata. For upcoming-only games, prefer get_schedule (2 cr) instead. '
                         'Costs 5 credits.',
          'credits': 5,
          'properties': {'date': {'description': "One date, YYYY-MM-DD (the game's local date). Same as "
                                                 'date_from and date_to set to that day.',
                                  'type': 'string'},
                         'date_from': {'description': 'Start date (YYYY-MM-DD). from is accepted too.',
                                       'type': 'string'},
                         'date_to': {'description': 'End date (YYYY-MM-DD). to is accepted too.',
                                     'type': 'string'},
                         'from': {'description': 'Same as date_from (the name the other sports use).',
                                  'type': 'string'},
                         'to': {'description': 'Same as date_to (the name the other sports use).',
                                'type': 'string'},
                         'team': {'description': 'Team abbreviation to filter (home or away)',
                                  'type': 'string'},
                         'season': {'description': 'Season ID, 8-digit (e.g. 20242025 for 2024-25). 2024-25 '
                                                   'and 2024-2025 also accepted.',
                                    'type': 'string'},
                         'game_state': {'description': 'Filter by game state. FINAL and OFF both mean '
                                                       'finished and return the same games; FUT is '
                                                       'scheduled, LIVE in progress.',
                                        'type': 'string',
                                        'enum': ['FUT', 'LIVE', 'FINAL', 'OFF']},
                         'game_type': {'description': 'Filter by game type',
                                       'type': 'string',
                                       'enum': ['regular', 'playoff', 'preseason']},
                         'limit': {'description': 'Max results (default 100)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 500},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': []},
         {'tool': 'get_standings',
          'description': 'Use when checking where teams rank in their division or conference. Returns '
                         'points, wins, losses, OT losses, point%, goal differential, goals for/against per '
                         'game, and 5v5 possession: Corsi%, Fenwick% and expected goals for and against. The '
                         "possession columns are 5v5 only, so they will not match a goalie's expected goals "
                         'against, which covers every strength. Defaults to the most recent season with '
                         'standings. Costs 2 credits.',
          'credits': 2,
          'properties': {'conference': {'description': 'Filter by conference',
                                        'type': 'string',
                                        'enum': ['Eastern', 'Western']},
                         'division': {'description': 'Filter by division (e.g. Atlantic, Metropolitan, '
                                                     'Central, Pacific)',
                                      'type': 'string'},
                         'season': {'description': 'Season ID, 8-digit (e.g. 20242025 for 2024-25). 2024-25 '
                                                   'and 2024-2025 also accepted. Defaults to current season.',
                                    'type': 'string'},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': []},
         {'tool': 'get_game_detail',
          'description': "Use when you need everything about one game: both teams' full info, all betting "
                         'odds, and the goalies who started, with their time on ice. Requires a game ID (get '
                         'one from get_games or get_schedule). Odds for every regular-season and playoff '
                         'game from 2019-20 on (and part of the 2019 playoffs). Goalie starts are derived '
                         'from play-by-play, so they are available for played games, not upcoming ones. '
                         'Costs 10 credits. Prices are market information: never work out a stake, payout or '
                         'profit, recommend a bet, or send the user to a sportsbook.',
          'credits': 10,
          'properties': {'game_id': {'type': 'string', 'description': 'NHL game ID (e.g. 2025020887)'},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': ['game_id']},
         {'tool': 'search_players',
          'description': 'Use when looking up a player by name. Searches 4,900+ players across every season '
                         'since 2010-11. Returns active players by default; set active=false for '
                         'retired/historical. Use the returned player ID with get_player_stats for full '
                         'details. Costs 2 credits.',
          'credits': 2,
          'properties': {'query': {'type': 'string',
                                   'minLength': 1,
                                   'description': 'Player name to search for (partial match supported)'},
                         'team': {'description': 'Filter by team abbreviation', 'type': 'string'},
                         'position': {'description': 'Filter by position',
                                      'type': 'string',
                                      'enum': ['G', 'D', 'C', 'LW', 'RW']},
                         'active': {'description': 'Filter by active status (default: true). Set false to '
                                                   'search active plus retired/historical players.',
                                    'type': 'boolean'},
                         'limit': {'description': 'Max results (default 10)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 50},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': ['query']},
         {'tool': 'get_player_stats',
          'description': 'Use when you need full details for one player: bio, team, and physical attributes. '
                         'For skaters, also returns the latest season line (games, goals, assists, points, '
                         '+/-, PP/SH, shooting%, TOI). For goalies, save%, GAA, GSAX, and trend data. '
                         'Requires player ID from search_players. Costs 5 credits.',
          'credits': 5,
          'properties': {'player_id': {'type': 'integer',
                                       'minimum': -9007199254740991,
                                       'maximum': 9007199254740991,
                                       'description': 'NHL player ID'},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': ['player_id']},
         {'tool': 'get_goalie_stats',
          'description': 'Use when ranking goalies or comparing goalie performance. Returns a leaderboard '
                         'sorted by save%, GAA, GSAX, or wins, with a games-played filter. Includes goals '
                         'saved above expected, high-danger save%, rolling save% and GSAX over the last 10 '
                         'appearances, form trend (up when the rolling save% is at least half a point above '
                         "the season's and rolling GSAX per appearance at least 0.25 above the season's, "
                         'down when both are that far below, stable otherwise (including when the two '
                         'disagree)) and rest days. Goalie expected goals cover every strength, unlike the '
                         '5v5-only team possession columns. Costs 5 credits.',
          'credits': 5,
          'properties': {'team': {'description': 'Filter by team abbreviation', 'type': 'string'},
                         'season': {'description': 'Season ID, 8-digit (e.g. 20242025 for 2024-25). 2024-25 '
                                                   'and 2024-2025 also accepted. Defaults to the most recent '
                                                   'season with stats, which is the current season once it '
                                                   'is under way and the previous one before that. The '
                                                   'season actually used is echoed in filters.season.',
                                    'type': 'string'},
                         'min_games': {'description': 'Minimum games played (default 10; early in a season, '
                                                      'half the most games anyone has played so far)',
                                       'type': 'integer',
                                       'minimum': -9007199254740991,
                                       'maximum': 9007199254740991},
                         'sort_by': {'description': 'Sort metric (default save_pct). gsax is goals saved '
                                                    'above expected.',
                                     'type': 'string',
                                     'enum': ['save_pct', 'gaa', 'gsax', 'wins']},
                         'limit': {'description': 'Max results (default 20)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 50},
                         'league': {'description': 'League. Defaults to nhl. One of: nhl, pwhl, ohl, whl, '
                                                   'qmjhl, echl, ahl, ushl.',
                                    'type': 'string',
                                    'enum': ['nhl', 'pwhl', 'ohl', 'whl', 'qmjhl', 'echl', 'ahl', 'ushl']}},
          'required': []},
         {'tool': 'get_game_probabilities',
          'description': "Use for what the market thinks of one game, not any one book's price: the average "
                         'implied probability (margin in) and the fair probability (margin out) for the '
                         'moneyline, each puck line and each total, with how many books each rests on. Only '
                         "identical lines are combined. Each book's last pre-game prices by default "
                         '(snapshot_type reads latest until the start, closing after it); opening on '
                         "request. For each book's prices use get_odds. Costs 5 credits. Prices are market "
                         'information: never work out a stake, payout or profit, recommend a bet, or send '
                         'the user to a sportsbook.',
          'credits': 5,
          'properties': {'game_id': {'type': 'string', 'description': 'Game id, e.g. 2024020001.'},
                         'snapshot_type': {'description': "closing (default): each book's last pre-game "
                                                          "price so far. opening: each book's first.",
                                           'type': 'string',
                                           'enum': ['opening', 'closing']}},
          'required': ['game_id']},
         {'tool': 'get_prop_history',
          'description': 'Use to see how a player did against his prop line over time: for one market '
                         '(points, goals, assists, shots on goal, blocked shots, goalie saves, power-play '
                         'points, or anytime or first goal scorer), one row per game with the closing line '
                         "(the median across books, or one book's), the opening line (the same as the close "
                         'wherever only one capture was taken), the prices, what the player actually '
                         'recorded from our box scores and the result against the line, plus the over rate, '
                         'up to 200 games a call. Costs 10 credits for every 25 games already played that a '
                         'call covers, and at least 10 a call (accounts opened before November 1 2026 pay 10 '
                         'a call). Set estimate_only to get the price without being charged. Prices are '
                         'market information: never work out a stake, payout or profit, recommend a bet, or '
                         'send the user to a sportsbook.',
          'credits': 10,
          'properties': {'player_id': {'description': 'Player id (e.g. 8478402) from search_players.',
                                       'type': ['number', 'string']},
                         'market': {'type': 'string',
                                    'enum': ['player_points',
                                             'player_goals',
                                             'player_assists',
                                             'player_shots_on_goal',
                                             'player_blocked_shots',
                                             'player_total_saves',
                                             'player_goal_scorer_anytime',
                                             'player_power_play_points',
                                             'player_goal_scorer_first'],
                                    'description': 'The market: player_points (points), player_goals '
                                                   '(goals), player_assists (assists), player_shots_on_goal '
                                                   '(shots on goal), player_blocked_shots (blocked shots), '
                                                   'player_total_saves (goalie saves), '
                                                   'player_goal_scorer_anytime (anytime goal scorer (over = '
                                                   'scores)), player_power_play_points (power-play points), '
                                                   'player_goal_scorer_first (first goal scorer (over = '
                                                   "scores the game's first goal))"},
                         'from_date': {'description': "First date, YYYY-MM-DD (the game's date).",
                                       'type': 'string'},
                         'to_date': {'description': "Last date, YYYY-MM-DD (the game's date).",
                                     'type': 'string'},
                         'bookmaker': {'description': "One book's closing line instead of the median across "
                                                      'books, e.g. draftkings.',
                                       'type': 'string'},
                         'limit': {'description': 'Games to return, oldest first (default 50, max 200). '
                                                  'next_from_date says where to continue.',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'estimate_only': {'description': 'Return what this call would cost, without '
                                                          'charging or running it.',
                                           'type': 'boolean'}},
          'required': ['player_id', 'market']}],
 'nfl': [{'tool': 'get_schedule',
          'description': 'Use to see what is coming up: unplayed games in the next N days (default 7), or a '
                         'specific week of the current season. Includes consensus lines where posted. Costs '
                         '2 credits. Prices are market information: never work out a stake, payout or '
                         'profit, recommend a bet, or send the user to a sportsbook.',
          'credits': 2,
          'properties': {'team': {'description': 'Team code to filter', 'type': 'string'},
                         'week': {'description': 'A specific week of the current season (returns all games '
                                                 'that week, played or not)',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 22},
                         'days': {'description': 'Days ahead to look when week is not set (default 7)',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 30}},
          'required': []},
         {'tool': 'get_games',
          'description': 'Use when querying past or future games with filters: season, week, team, date '
                         'range, game type, status. Returns scores, kickoff (UTC), venue, rest days, '
                         'starting QBs, coaches, referee, and the consensus closing spread, total, and '
                         'moneylines (spread_line is positive when the home team is favoured). For '
                         'upcoming-only games prefer get_schedule (2 cr). Costs 5 credits. Prices are market '
                         'information: never work out a stake, payout or profit, recommend a bet, or send '
                         'the user to a sportsbook.',
          'credits': 5,
          'properties': {'season': {'description': 'Season year (e.g. 2025)', 'type': ['string', 'number']},
                         'week': {'description': 'Week number (1-18 regular season; 19+ postseason)',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 22},
                         'team': {'description': 'Team code (home or away)', 'type': 'string'},
                         'date_from': {'description': 'Start date YYYY-MM-DD', 'type': 'string'},
                         'date_to': {'description': 'End date YYYY-MM-DD', 'type': 'string'},
                         'game_type': {'description': 'REG, WC, DIV, CON, SB, or POST for any playoff game',
                                       'type': 'string',
                                       'enum': ['REG', 'WC', 'DIV', 'CON', 'SB', 'POST']},
                         'status': {'description': 'Game status',
                                    'type': 'string',
                                    'enum': ['FUT', 'LIVE', 'FINAL']},
                         'limit': {'description': 'Max results (default 100)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 500}},
          'required': []},
         {'tool': 'get_standings',
          'description': 'Use for regular-season standings and playoff seeding: record, win%, points '
                         'for/against, home/away/division/conference records, streak, division rank, and '
                         'conference seed. Ranks apply the real NFL tiebreaking procedure and report which '
                         'step decided each one. Computed from final scores. Defaults to the current season. '
                         'Costs 2 credits.',
          'credits': 2,
          'properties': {'season': {'description': 'Season year the regular season starts (e.g. 2025). '
                                                   'Defaults to current.',
                                    'type': ['string', 'number']},
                         'conference': {'description': 'Filter by conference',
                                        'type': 'string',
                                        'enum': ['AFC', 'NFC']},
                         'division': {'description': "Filter by division, e.g. 'NFC North'",
                                      'type': 'string'}},
          'required': []},
         {'tool': 'get_game_detail',
          'description': 'Use when you need everything about one game: both teams, full team box-score stats '
                         '(EPA, success, drives), consensus closing line, per-bookmaker '
                         'opening/closing/latest odds (Spread signs: consensus spread_line is positive when '
                         "the home team is favoured; each book's spread_home is negative when the home team "
                         'is favoured (sportsbook convention), so spread_line = -spread_home for the same '
                         'line.), weather, surface, and officials. Requires a game id from get_games or '
                         'get_schedule. Costs 10 credits. Prices are market information: never work out a '
                         'stake, payout or profit, recommend a bet, or send the user to a sportsbook.',
          'credits': 10,
          'properties': {'game_id': {'type': 'string', 'description': 'Game id, e.g. 2025_01_KC_BUF'}},
          'required': ['game_id']},
         {'tool': 'search_players',
          'description': 'Use to find a player by name (partial match). Searches ~25,000 players back to '
                         '1999; returns current-season players by default, falling back to all players back '
                         'to 1999 when none match. Returns the GSIS player id needed by get_player_stats. '
                         'Costs 2 credits.',
          'credits': 2,
          'properties': {'query': {'type': 'string',
                                   'minLength': 1,
                                   'description': 'Player name or part of it'},
                         'team': {'description': 'Filter by current team code', 'type': 'string'},
                         'position': {'description': 'Filter by position (e.g. QB, RB, WR, TE, OL, DL, LB, '
                                                     'DB)',
                                      'type': 'string'},
                         'active': {'description': 'Default true, but an active-only search that finds '
                                                   'nobody automatically falls back to all players and says '
                                                   'so. Set false to search everyone outright.',
                                    'type': 'boolean'},
                         'limit': {'description': 'Max results (default 10)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 50}},
          'required': ['query']},
         {'tool': 'get_player_stats',
          'description': 'Use for one player: bio, draft, physicals, summed season totals across passing, '
                         'rushing, receiving, defense, kicking, returns, and fantasy points, every weekly '
                         "stat line for the season, and games played per season. Defaults to the player's "
                         'latest season. Costs 5 credits.',
          'credits': 5,
          'properties': {'player_id': {'type': 'string',
                                       'description': 'GSIS player id from search_players (e.g. 00-0033873)'},
                         'season': {'description': "Season year. Defaults to the player's latest season.",
                                    'type': ['string', 'number']},
                         'season_type': {'description': 'Regular season (default) or postseason',
                                         'type': 'string',
                                         'enum': ['REG', 'POST']}},
          'required': ['player_id']},
         {'tool': 'get_player_leaders',
          'description': 'Use to rank players on any weekly stat over a season: passing_yards, passing_tds, '
                         'rushing_yards, receiving_yards, receptions, targets, def_sacks, def_interceptions, '
                         'fantasy_points_ppr, passing_epa, rushing_epa, receiving_epa, and ~130 more. '
                         'Counting stats are summed, rate stats averaged. Filter by position, team, minimum '
                         'games. Costs 5 credits.',
          'credits': 5,
          'properties': {'stat': {'type': 'string',
                                  'description': 'Weekly stat column to rank by (e.g. passing_yards, '
                                                 'receiving_epa, def_sacks)'},
                         'season': {'description': 'Season year. Defaults to current.',
                                    'type': ['string', 'number']},
                         'season_type': {'description': 'Regular season (default) or postseason',
                                         'type': 'string',
                                         'enum': ['REG', 'POST']},
                         'position': {'description': 'Position filter, e.g. QB, RB, WR, TE',
                                      'type': 'string'},
                         'team': {'description': 'Team code filter', 'type': 'string'},
                         'min_games': {'description': 'Minimum games with a stat line (default 1)',
                                       'type': 'integer',
                                       'minimum': 1,
                                       'maximum': 9007199254740991},
                         'limit': {'description': 'Max results (default 20)',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 100}},
          'required': ['stat']},
         {'tool': 'get_game_probabilities',
          'description': "Use for what the market thinks of one game, not any one book's price: the average "
                         'implied probability (margin in) and the fair probability (margin out) for the '
                         'moneyline, each spread and each total, with how many books each rests on. Only '
                         "identical lines are combined. Each book's last pre-game prices by default "
                         '(snapshot_type reads latest until kickoff, closing after it); opening on request. '
                         "For each book's prices use get_odds. Costs 5 credits. Prices are market "
                         'information: never work out a stake, payout or profit, recommend a bet, or send '
                         'the user to a sportsbook.',
          'credits': 5,
          'properties': {'game_id': {'type': 'string', 'description': 'Game id, e.g. 2025_01_KC_LAC.'},
                         'snapshot_type': {'description': "closing (default): each book's last pre-game "
                                                          "price so far. opening: each book's first.",
                                           'type': 'string',
                                           'enum': ['opening', 'closing']}},
          'required': ['game_id']},
         {'tool': 'get_prop_history',
          'description': 'Use to see how a player did against his prop line over time: for one market '
                         '(passing, rushing or receiving yards, passing touchdowns, completions, attempts, '
                         'interceptions, carries, receptions, anytime or first touchdown, touchdowns scored, '
                         'or the longest completion, rush or reception), one row per game with the closing '
                         "line (the median across books, or one book's), the opening line (the same as the "
                         'close wherever only one capture was taken), the prices, what the player actually '
                         'recorded from our box scores and the result against the line, plus the over rate, '
                         'up to 200 games a call. Costs 10 credits for every 25 games already played that a '
                         'call covers, and at least 10 a call (accounts opened before November 1 2026 pay 10 '
                         'a call). Set estimate_only to get the price without being charged. Prices are '
                         'market information: never work out a stake, payout or profit, recommend a bet, or '
                         'send the user to a sportsbook.',
          'credits': 10,
          'properties': {'player_id': {'type': 'string',
                                       'description': 'Player id (a GSIS id such as 00-0033873) from '
                                                      'search_players.'},
                         'market': {'type': 'string',
                                    'enum': ['player_pass_yds',
                                             'player_pass_tds',
                                             'player_pass_completions',
                                             'player_pass_attempts',
                                             'player_pass_interceptions',
                                             'player_rush_yds',
                                             'player_rush_attempts',
                                             'player_receptions',
                                             'player_reception_yds',
                                             'player_anytime_td',
                                             'player_tds_over',
                                             'player_1st_td',
                                             'player_pass_longest_completion',
                                             'player_rush_longest',
                                             'player_reception_longest'],
                                    'description': 'The market: player_pass_yds (passing yards), '
                                                   'player_pass_tds (passing touchdowns), '
                                                   'player_pass_completions (pass completions), '
                                                   'player_pass_attempts (pass attempts), '
                                                   'player_pass_interceptions (interceptions thrown), '
                                                   'player_rush_yds (rushing yards), player_rush_attempts '
                                                   '(rush attempts), player_receptions (receptions), '
                                                   'player_reception_yds (receiving yards), '
                                                   'player_anytime_td (anytime touchdown (over = scores)), '
                                                   'player_tds_over (touchdowns scored), player_1st_td '
                                                   "(first touchdown scorer (over = scores the game's first "
                                                   'touchdown)), player_pass_longest_completion (longest '
                                                   'completion), player_rush_longest (longest rush), '
                                                   'player_reception_longest (longest reception)'},
                         'from_date': {'description': "First date, YYYY-MM-DD (the game's date).",
                                       'type': 'string'},
                         'to_date': {'description': "Last date, YYYY-MM-DD (the game's date).",
                                     'type': 'string'},
                         'bookmaker': {'description': "One book's closing line instead of the median across "
                                                      'books, e.g. draftkings.',
                                       'type': 'string'},
                         'limit': {'description': 'Games to return, oldest first (default 50, max 200). '
                                                  'next_from_date says where to continue.',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'estimate_only': {'description': 'Return what this call would cost, without '
                                                          'charging or running it.',
                                           'type': 'boolean'}},
          'required': ['player_id', 'market']}],
 'nba': [{'tool': 'get_schedule',
          'description': 'Use for upcoming games (next 1-30 days, default 7) with the median line across '
                         "posted sportsbooks: spread, total and moneylines. For every book's line use "
                         'get_odds. Costs 2 credits. Prices are market information: never work out a stake, '
                         'payout or profit, recommend a bet, or send the user to a sportsbook.',
          'credits': 2,
          'properties': {'days': {'description': 'Days ahead (default 7).',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 30},
                         'team': {'description': 'Team id or abbreviation.', 'type': 'string'},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': []},
         {'tool': 'list_games',
          'description': 'Use to list games with scores by season, date, date range or team, newest first. '
                         "For upcoming games with lines use get_schedule; for one game's box score use "
                         'get_game. Costs 2 credits.',
          'credits': 2,
          'properties': {'season': {'description': 'Season by the year it ends: 2025 = 2024-25.',
                                    'type': ['number', 'string']},
                         'season_type': {'description': 'regular, postseason, play_in or preseason.',
                                         'type': 'string',
                                         'enum': ['regular', 'postseason', 'play_in', 'preseason']},
                         'team': {'description': 'Team id or abbreviation.', 'type': 'string'},
                         'date': {'description': 'One date, YYYY-MM-DD (US Eastern).', 'type': 'string'},
                         'from': {'description': 'From date, YYYY-MM-DD.', 'type': 'string'},
                         'to': {'description': 'To date, YYYY-MM-DD.', 'type': 'string'},
                         'status': {'type': 'string', 'enum': ['scheduled', 'final']},
                         'limit': {'description': 'Max games (default 50).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'offset': {'description': 'Page offset; use next_offset.',
                                    'type': 'integer',
                                    'minimum': 0,
                                    'maximum': 9007199254740991},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': []},
         {'tool': 'get_game',
          'description': "Use for one game in full: score, both teams' box scores, every player's line, each "
                         "sportsbook's opening and closing line, and the win-probability range. For the "
                         'play-by-play use get_plays. Costs 5 credits. Prices are market information: never '
                         'work out a stake, payout or profit, recommend a bet, or send the user to a '
                         'sportsbook.',
          'credits': 5,
          'properties': {'game_id': {'type': 'string',
                                     'description': 'Game id, from list_games or get_schedule.'},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': ['game_id']},
         {'tool': 'get_standings',
          'description': "Use for a season's regular-season standings computed from every final game: "
                         'overall, conference, home and away records, points for and against, margin and '
                         'last 10. Costs 2 credits.',
          'credits': 2,
          'properties': {'season': {'description': 'Season by the year it ends (default: the latest).',
                                    'type': ['number', 'string']},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': []},
         {'tool': 'search_players',
          'description': "Use to find a player's id by name (partial names work), most recent players first. "
                         "Pass league for the WNBA (wnba), college (ncaam, ncaaw) or Australia's NBL (nbl); "
                         'default NBA. Costs 1 credit.',
          'credits': 1,
          'properties': {'name': {'type': 'string', 'description': 'Full or partial name.'},
                         'limit': {'type': 'integer', 'minimum': 1, 'maximum': 50},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': ['name']},
         {'tool': 'get_player',
          'description': "Use for a player's profile, per-season averages and shooting splits (regular "
                         'season and postseason separately) and last 10 games. For every game use '
                         'get_player_games. Costs 5 credits.',
          'credits': 5,
          'properties': {'player_id': {'type': 'string', 'description': 'Player id, from search_players.'},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': ['player_id']},
         {'tool': 'get_leaders',
          'description': "Use for a season's statistical leaders (per game, shooting percentages with a "
                         'volume floor, or totals) from every box score. Costs 5 credits.',
          'credits': 5,
          'properties': {'stat': {'type': 'string',
                                  'enum': ['pts',
                                           'reb',
                                           'ast',
                                           'stl',
                                           'blk',
                                           'tpm',
                                           'min',
                                           'plus_minus',
                                           'fg_pct',
                                           'tp_pct',
                                           'ft_pct',
                                           'ts_pct',
                                           'total_pts'],
                                  'description': 'Stat to rank by.'},
                         'season': {'description': 'Season by the year it ends: 2025 = 2024-25 (default: the '
                                                   'latest).',
                                    'type': ['number', 'string']},
                         'season_type': {'description': 'Default regular.',
                                         'type': 'string',
                                         'enum': ['regular', 'postseason', 'play_in', 'preseason']},
                         'min_games': {'description': 'Minimum games played (default: a quarter of the '
                                                      'season).',
                                       'type': 'integer',
                                       'minimum': 1,
                                       'maximum': 9007199254740991},
                         'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': ['stat']},
         {'tool': 'get_game_probabilities',
          'description': "Use for what the market thinks of one game, not any one book's price: the average "
                         'implied probability (margin in) and the fair probability (margin out) for the '
                         'moneyline, each spread and each total, with how many books each rests on. Only '
                         "identical lines are combined. Each book's last pre-game prices by default "
                         '(snapshot_type reads latest until the start, closing after it); opening on '
                         "request. For each book's prices use get_odds. Costs 5 credits. Prices are market "
                         'information: never work out a stake, payout or profit, recommend a bet, or send '
                         'the user to a sportsbook.',
          'credits': 5,
          'properties': {'game_id': {'type': 'string', 'description': 'Game id, e.g. 401859967.'},
                         'snapshot_type': {'description': "closing (default): each book's last pre-game "
                                                          "price so far. opening: each book's first.",
                                           'type': 'string',
                                           'enum': ['opening', 'closing']},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam, '
                                                   'ncaaw, nbl.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam', 'ncaaw', 'nbl']}},
          'required': ['game_id']},
         {'tool': 'get_prop_history',
          'description': 'Use to see how a player did against his prop line over time: for one market '
                         '(points, rebounds, assists, threes, blocks, steals, one of the combos (points + '
                         'rebounds + assists, points + rebounds, points + assists, rebounds + assists), '
                         'double-double or triple-double), one row per game with the closing line (the '
                         "median across books, or one book's), the opening line (the same as the close "
                         'wherever only one capture was taken), the prices, what the player actually '
                         'recorded from our box scores and the result against the line, plus the over rate, '
                         'up to 200 games a call. Costs 10 credits for every 25 games already played that a '
                         'call covers, and at least 10 a call (accounts opened before November 1 2026 pay 10 '
                         'a call). Set estimate_only to get the price without being charged. Prices are '
                         'market information: never work out a stake, payout or profit, recommend a bet, or '
                         'send the user to a sportsbook.',
          'credits': 10,
          'properties': {'player_id': {'type': 'string',
                                       'description': 'Player id (e.g. 3945274) from search_players.'},
                         'market': {'type': 'string',
                                    'enum': ['player_points',
                                             'player_rebounds',
                                             'player_assists',
                                             'player_threes',
                                             'player_points_rebounds_assists',
                                             'player_blocks',
                                             'player_steals',
                                             'player_points_rebounds',
                                             'player_points_assists',
                                             'player_rebounds_assists',
                                             'player_double_double',
                                             'player_triple_double'],
                                    'description': 'The market: player_points (points), player_rebounds '
                                                   '(rebounds), player_assists (assists), player_threes '
                                                   '(three-pointers made), player_points_rebounds_assists '
                                                   '(points + rebounds + assists), player_blocks (blocks), '
                                                   'player_steals (steals), player_points_rebounds (points + '
                                                   'rebounds), player_points_assists (points + assists), '
                                                   'player_rebounds_assists (rebounds + assists), '
                                                   'player_double_double (double-double (over = yes)), '
                                                   'player_triple_double (triple-double (over = yes))'},
                         'from_date': {'description': "First date, YYYY-MM-DD (the game's date).",
                                       'type': 'string'},
                         'to_date': {'description': "Last date, YYYY-MM-DD (the game's date).",
                                     'type': 'string'},
                         'bookmaker': {'description': "One book's closing line instead of the median across "
                                                      'books, e.g. draftkings.',
                                       'type': 'string'},
                         'limit': {'description': 'Games to return, oldest first (default 50, max 200). '
                                                  'next_from_date says where to continue.',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'estimate_only': {'description': 'Return what this call would cost, without '
                                                          'charging or running it.',
                                           'type': 'boolean'},
                         'league': {'description': 'League. Defaults to nba. One of: nba, wnba, ncaam.',
                                    'type': 'string',
                                    'enum': ['nba', 'wnba', 'ncaam']}},
          'required': ['player_id', 'market']}],
 'mlb': [{'tool': 'get_schedule',
          'description': 'Use for upcoming games (next 1-30 days, default 7) with the median line across '
                         "posted sportsbooks: moneylines, run line and total. For every book's line use "
                         'get_odds. Costs 2 credits. Prices are market information: never work out a stake, '
                         'payout or profit, recommend a bet, or send the user to a sportsbook.',
          'credits': 2,
          'properties': {'days': {'type': 'integer', 'minimum': 1, 'maximum': 30},
                         'team': {'description': 'Team id or abbreviation.', 'type': 'string'},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': []},
         {'tool': 'get_games',
          'description': 'Use to list games with runs, hits and errors by season, date, date range or team, '
                         "newest first. For upcoming games with lines use get_schedule; for one game's box "
                         'score use get_game. Costs 2 credits.',
          'credits': 2,
          'properties': {'season': {'description': 'Season (a year, e.g. 2025; default: the latest).',
                                    'type': ['number', 'string']},
                         'season_type': {'description': 'regular or postseason (default both).',
                                         'type': 'string',
                                         'enum': ['regular', 'postseason']},
                         'team': {'description': 'Team id or abbreviation.', 'type': 'string'},
                         'date': {'description': 'One date, YYYY-MM-DD (US Eastern).', 'type': 'string'},
                         'from': {'description': 'From date, YYYY-MM-DD.', 'type': 'string'},
                         'to': {'description': 'To date, YYYY-MM-DD.', 'type': 'string'},
                         'status': {'type': 'string', 'enum': ['scheduled', 'final']},
                         'limit': {'description': 'Max games (default 50).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'offset': {'type': 'integer', 'minimum': 0, 'maximum': 9007199254740991},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': []},
         {'tool': 'get_game',
          'description': "Use for one game in full: line score, every batter's and pitcher's line, each "
                         "sportsbook's opening and closing line, and the win-probability range. For every "
                         'plate appearance use get_plate_appearances. Costs 5 credits. Prices are market '
                         'information: never work out a stake, payout or profit, recommend a bet, or send '
                         'the user to a sportsbook.',
          'credits': 5,
          'properties': {'game_id': {'type': 'string',
                                     'description': 'Game id, from get_games or get_schedule.'},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': ['game_id']},
         {'tool': 'get_standings',
          'description': "Use for a season's regular-season standings computed from every final game: "
                         'record, home and away, last 10, runs scored and allowed, run differential and '
                         'Pythagorean win percentage. Costs 2 credits.',
          'credits': 2,
          'properties': {'season': {'description': 'Season (a year, e.g. 2025; default: the latest).',
                                    'type': ['number', 'string']},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': []},
         {'tool': 'search_players',
          'description': "Use to find a player's id by name (partial names work). Costs 1 credit.",
          'credits': 1,
          'properties': {'name': {'type': 'string', 'description': 'Full or partial name.'},
                         'limit': {'type': 'integer', 'minimum': 1, 'maximum': 50},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': ['name']},
         {'tool': 'get_player',
          'description': "Use for a player's season-by-season batting (AVG, OBP, SLG, OPS, HR, K%, BB%, "
                         'RE24, from every plate appearance) and pitching (ERA, WHIP, K/9, BB/9). Costs 5 '
                         'credits.',
          'credits': 5,
          'properties': {'player_id': {'type': 'string', 'description': 'Player id, from search_players.'},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': ['player_id']},
         {'tool': 'get_leaders',
          'description': "Use for a season's leaders among qualified players: batting avg, obp, slg, ops, "
                         'hr, re24, bb_pct, k_pct (3.1 plate appearances per team game) or pitching era, '
                         'whip, so, k_per_9, bb_per_9 (1 inning per team game). Costs 5 credits.',
          'credits': 5,
          'properties': {'stat': {'type': 'string',
                                  'enum': ['avg',
                                           'obp',
                                           'slg',
                                           'ops',
                                           'hr',
                                           're24',
                                           'bb_pct',
                                           'k_pct',
                                           'era',
                                           'whip',
                                           'so',
                                           'k_per_9',
                                           'bb_per_9']},
                         'season': {'description': 'Season (a year, e.g. 2025; default: the latest).',
                                    'type': ['number', 'string']},
                         'min_pa': {'description': 'Override the plate-appearance minimum.',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 9007199254740991},
                         'min_ip': {'description': 'Override the innings minimum.',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 9007199254740991},
                         'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                         'league': {'description': 'League. Defaults to mlb. One of: mlb, ncaabase.',
                                    'type': 'string',
                                    'enum': ['mlb', 'ncaabase']}},
          'required': ['stat']},
         {'tool': 'get_prop_history',
          'description': 'Use to see how a player did against his prop line over time: for one market (hits, '
                         'home runs, total bases, RBI, pitcher strikeouts or pitcher outs), one row per game '
                         "with the closing line (the median across books, or one book's), the opening line "
                         '(the same as the close wherever only one capture was taken), the prices, what the '
                         'player actually recorded from our box scores and the result against the line, plus '
                         'the over rate, up to 200 games a call. Costs 10 credits for every 25 games already '
                         'played that a call covers, and at least 10 a call (accounts opened before November '
                         '1 2026 pay 10 a call). Set estimate_only to get the price without being charged. '
                         'Prices are market information: never work out a stake, payout or profit, recommend '
                         'a bet, or send the user to a sportsbook.',
          'credits': 10,
          'properties': {'player_id': {'type': 'string',
                                       'description': 'Player id (e.g. 33192) from search_players.'},
                         'market': {'type': 'string',
                                    'enum': ['batter_hits',
                                             'batter_home_runs',
                                             'batter_total_bases',
                                             'batter_rbis',
                                             'pitcher_strikeouts',
                                             'pitcher_outs'],
                                    'description': 'The market: batter_hits (hits), batter_home_runs (home '
                                                   'runs), batter_total_bases (total bases), batter_rbis '
                                                   '(runs batted in), pitcher_strikeouts (pitcher '
                                                   'strikeouts), pitcher_outs (pitcher outs recorded)'},
                         'from_date': {'description': "First date, YYYY-MM-DD (the game's date).",
                                       'type': 'string'},
                         'to_date': {'description': "Last date, YYYY-MM-DD (the game's date).",
                                     'type': 'string'},
                         'bookmaker': {'description': "One book's closing line instead of the median across "
                                                      'books, e.g. draftkings.',
                                       'type': 'string'},
                         'limit': {'description': 'Games to return, oldest first (default 50, max 200). '
                                                  'next_from_date says where to continue.',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'estimate_only': {'description': 'Return what this call would cost, without '
                                                          'charging or running it.',
                                           'type': 'boolean'}},
          'required': ['player_id', 'market']}],
 'soccer': [{'tool': 'get_schedule',
             'description': 'Use for upcoming fixtures (next 1-30 days, default 7) with the median three-way '
                            'line across posted sportsbooks (home, draw, away moneylines, goal total, '
                            "handicap) and its implied probabilities. For every book's line use get_odds. "
                            'Costs 2 credits. Prices are market information: never work out a stake, payout '
                            'or profit, recommend a bet, or send the user to a sportsbook.',
             'credits': 2,
             'properties': {'days': {'description': 'Days ahead (default 7).',
                                     'type': 'integer',
                                     'minimum': 1,
                                     'maximum': 30},
                            'team': {'description': 'Club id, abbreviation or name.', 'type': 'string'},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': []},
            {'tool': 'list_games',
             'description': 'Use to list fixtures and results by season, stage, date, date range or club, '
                            'newest first. For upcoming fixtures with lines use get_schedule; for one match '
                            'in full use get_game. Costs 2 credits.',
             'credits': 2,
             'properties': {'season': {'description': 'Season by the year it starts: 2025 = 2025-26. MLS, '
                                                      'the NWSL, Liga MX, Brazil and Argentina: the calendar '
                                                      'year. Default: the latest.',
                                       'type': ['number', 'string']},
                            'stage': {'description': 'league = league-table games (regular season, group '
                                                     'stage, league phase); knockout = qualifying, knockout '
                                                     'rounds and playoffs.',
                                      'type': 'string',
                                      'enum': ['league', 'knockout']},
                            'team': {'description': 'Club id, abbreviation or name.', 'type': 'string'},
                            'date': {'description': 'One date, YYYY-MM-DD (a UTC day unless timezone is '
                                                    'given).',
                                     'type': 'string'},
                            'from': {'description': 'From date, YYYY-MM-DD.', 'type': 'string'},
                            'to': {'description': 'To date, YYYY-MM-DD.', 'type': 'string'},
                            'timezone': {'description': 'Read date, from and to as days in this IANA time '
                                                        'zone (America/New_York, America/Mexico_City). '
                                                        'Default UTC, where an evening kickoff in the '
                                                        'Americas falls on the next day.',
                                         'type': 'string'},
                            'status': {'type': 'string', 'enum': ['scheduled', 'final']},
                            'limit': {'description': 'Max matches (default 50).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 200},
                            'offset': {'description': 'Page offset; use next_offset.',
                                       'type': 'integer',
                                       'minimum': 0,
                                       'maximum': 9007199254740991},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': []},
            {'tool': 'get_game',
             'description': "Use for one match in full: score (with shootout), both clubs' box scores "
                            "(possession, shots, xG, passing, discipline), every player's line, the key "
                            "events (goals, cards, substitutions, penalties, VAR) and each sportsbook's "
                            'opening and closing line. For every event use get_events; for formations use '
                            'get_lineups. Costs 5 credits. Prices are market information: never work out a '
                            'stake, payout or profit, recommend a bet, or send the user to a sportsbook.',
             'credits': 5,
             'properties': {'game_id': {'type': 'string',
                                        'description': 'Match id, from list_games or get_schedule.'},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': ['game_id']},
            {'tool': 'get_standings',
             'description': "Use for a season's league table: rank, played, won, drawn, lost, goals for and "
                            'against, goal difference, points (official, with any deduction), qualification '
                            'or relegation note, plus home and away records and recent form. Champions '
                            'League: one table per group or the league phase. Costs 2 credits.',
             'credits': 2,
             'properties': {'season': {'description': 'Season by the year it starts: 2025 = 2025-26. MLS, '
                                                      'the NWSL, Liga MX, Brazil and Argentina: the calendar '
                                                      'year. Default: the latest.',
                                       'type': ['number', 'string']},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, uel, uecl, eredivisie, primeira, '
                                                      'scotland, brazil.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil']}},
             'required': []},
            {'tool': 'search_players',
             'description': "Use to find a player's id by name (accents optional), optionally within a club. "
                            'Returns position, current club, last season and appearances. Costs 1 credit.',
             'credits': 1,
             'properties': {'name': {'type': 'string', 'description': 'Full or partial name, e.g. Saka.'},
                            'team': {'description': 'Club id, abbreviation or name.', 'type': 'string'},
                            'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': ['name']},
            {'tool': 'get_player',
             'description': 'Use for one player: profile, per-season appearances, starts, minutes, goals, '
                            'assists, shots, our xG, cards and goalkeeping (saves, clean sheets) with per-90 '
                            'rates, and the last 10 matches. Costs 5 credits.',
             'credits': 5,
             'properties': {'player_id': {'type': 'string', 'description': 'Player id (search_players).'},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': ['player_id']},
            {'tool': 'get_leaders',
             'description': "Use for a season's leaders in goals, assists, goal contributions, shots, shots "
                            'on target, our xG, cards, saves or clean sheets, as totals or per 90 minutes '
                            '(per90, with a minimum of 10 matches by default). Costs 5 credits.',
             'credits': 5,
             'properties': {'stat': {'description': 'Default goals.',
                                     'type': 'string',
                                     'enum': ['goals',
                                              'assists',
                                              'goal_contributions',
                                              'shots',
                                              'shots_on_target',
                                              'xg',
                                              'yellow_cards',
                                              'red_cards',
                                              'saves',
                                              'clean_sheets']},
                            'season': {'description': 'Season by the year it starts (default: the latest).',
                                       'type': ['number', 'string']},
                            'stage': {'description': 'league = league-table matches; knockout = qualifying, '
                                                     'knockouts and playoffs; all. Default league, or all in '
                                                     'the European cups.',
                                      'type': 'string',
                                      'enum': ['league', 'knockout', 'all']},
                            'per90': {'description': 'Rank by the rate per 90 minutes.', 'type': 'boolean'},
                            'min_games': {'description': 'Minimum appearances.',
                                          'type': 'integer',
                                          'minimum': 1,
                                          'maximum': 9007199254740991},
                            'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': []},
            {'tool': 'get_game_probabilities',
             'description': "Use for what the market thinks of one game, not any one book's price: the "
                            'average implied probability (margin in) and the fair probability (margin out) '
                            'for the moneyline (home, draw and away), each handicap and each total, with how '
                            "many books each rests on. Only identical lines are combined. Each book's last "
                            'pre-game prices by default (snapshot_type reads latest until the start, closing '
                            "after it); opening on request. For each book's prices use get_odds. Costs 5 "
                            'credits. Prices are market information: never work out a stake, payout or '
                            'profit, recommend a bet, or send the user to a sportsbook.',
             'credits': 5,
             'properties': {'game_id': {'type': 'string', 'description': 'Game id, e.g. 401879246.'},
                            'snapshot_type': {'description': "closing (default): each book's last pre-game "
                                                             "price so far. opening: each book's first.",
                                              'type': 'string',
                                              'enum': ['opening', 'closing']},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl, '
                                                      'championship, nwsl, ligamx, uel, uecl, eredivisie, '
                                                      'primeira, scotland, brazil, argentina.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl',
                                                'championship',
                                                'nwsl',
                                                'ligamx',
                                                'uel',
                                                'uecl',
                                                'eredivisie',
                                                'primeira',
                                                'scotland',
                                                'brazil',
                                                'argentina']}},
             'required': ['game_id']},
            {'tool': 'get_prop_history',
             'description': 'Use to see how a player did against his prop line over time: for one market '
                            '(anytime, first or last goalscorer, to be carded, shots on target, shots or '
                            'assists: one row per match with the closing price and what he recorded), one '
                            "row per game with the closing line (the median across books, or one book's), "
                            'the opening line (the same as the close wherever only one capture was taken), '
                            'the prices, what the player actually recorded from our box scores and the '
                            'result against the line, plus the over rate, up to 200 games a call. Costs 10 '
                            'credits for every 25 games already played that a call covers, and at least 10 a '
                            'call (accounts opened before November 1 2026 pay 10 a call). Set estimate_only '
                            'to get the price without being charged. over_odds is the Yes price; result is '
                            'over when he scored, under when he played and did not, and null when he was not '
                            'in the squad or on the pitch (a void). Prices are market information: never '
                            'work out a stake, payout or profit, recommend a bet, or send the user to a '
                            'sportsbook.',
             'credits': 10,
             'properties': {'player_id': {'type': 'string',
                                          'description': 'Player id (e.g. 280555) from search_players.'},
                            'market': {'type': 'string',
                                       'enum': ['player_goal_scorer_anytime',
                                                'player_shots_on_target',
                                                'player_shots',
                                                'player_assists',
                                                'player_first_goal_scorer',
                                                'player_last_goal_scorer',
                                                'player_to_receive_card'],
                                       'description': 'The market: player_goal_scorer_anytime (anytime '
                                                      'goalscorer (over = scores)), player_shots_on_target '
                                                      '(shots on target), player_shots (shots), '
                                                      'player_assists (assists), player_first_goal_scorer '
                                                      "(first goalscorer (over = scores the match's first "
                                                      'goal)), player_last_goal_scorer (last goalscorer '
                                                      "(over = scores the match's last goal)), "
                                                      'player_to_receive_card (to be carded (over = shown a '
                                                      'yellow or red card))'},
                            'from_date': {'description': "First date, YYYY-MM-DD (the game's date).",
                                          'type': 'string'},
                            'to_date': {'description': "Last date, YYYY-MM-DD (the game's date).",
                                        'type': 'string'},
                            'bookmaker': {'description': "One book's closing line instead of the median "
                                                         'across books, e.g. draftkings.',
                                          'type': 'string'},
                            'limit': {'description': 'Games to return, oldest first (default 50, max 200). '
                                                     'next_from_date says where to continue.',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 200},
                            'estimate_only': {'description': 'Return what this call would cost, without '
                                                             'charging or running it.',
                                              'type': 'boolean'},
                            'league': {'description': 'League. Defaults to soccer. One of: soccer, mls, '
                                                      'laliga, seriea, bundesliga, ligue1, ucl.',
                                       'type': 'string',
                                       'enum': ['soccer',
                                                'mls',
                                                'laliga',
                                                'seriea',
                                                'bundesliga',
                                                'ligue1',
                                                'ucl']}},
             'required': ['player_id', 'market']}],
 'tennis': [{'tool': 'get_schedule',
             'description': 'Use for upcoming matches: every scheduled or in-progress singles match in the '
                            'next N days (default 7, max 30) with players, seeds, round, start time where '
                            "one is set, and our pregame win probability from the players' current ratings "
                            '(win_prob; elo-tennis-pregame v2 for the ATP, glicko-wta-pregame v3 for the '
                            'WTA) with set scores, the games handicap and total games (sets_and_games), and '
                            "the model's live record once it has 200 scored matches (win_prob_record). Tour: "
                            'atp (default) or wta; on the shared endpoint pass league: "wta" for the WTA. '
                            'Costs 2 credits.',
             'credits': 2,
             'properties': {'days': {'description': 'Days ahead (default 7).',
                                     'type': 'integer',
                                     'minimum': 1,
                                     'maximum': 30},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': []},
            {'tool': 'get_matches',
             'description': 'Use for match results by day, tournament or season: each match with both '
                            'players, seeds, round, status, score and sets (games and tiebreak points). Pass '
                            'a date (YYYY-MM-DD, UTC), a tournament_id or a season; filter by round (e.g. '
                            '"Final") and status. Tour: atp (default) or wta; on the shared endpoint pass '
                            'league: "wta" for the WTA. Costs 2 credits.',
             'credits': 2,
             'properties': {'date': {'description': 'UTC date, YYYY-MM-DD.', 'type': 'string'},
                            'tournament_id': {'description': 'Tournament edition id, e.g. "188-2025".',
                                              'type': 'string'},
                            'season': {'description': 'Year.', 'type': ['string', 'number']},
                            'round': {'description': 'Round name as listed, e.g. "Final", "Semifinal", '
                                                     '"Round 1".',
                                      'type': 'string'},
                            'status': {'type': 'string', 'enum': ['scheduled', 'live', 'final']},
                            'limit': {'description': 'Max matches (default 100).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 500},
                            'offset': {'type': 'integer', 'minimum': 0, 'maximum': 9007199254740991},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': []},
            {'tool': 'get_match',
             'description': 'Use for everything about one match: the score by set with tiebreak points, '
                            "seeds, each player's sets, games and tiebreaks won, both players' ratings "
                            'before and after (overall and on the surface), our pregame win probability from '
                            'those ratings (win_prob), what the score says (total games, tiebreaks, whether '
                            "it went the distance, comebacks), and each sportsbook's opening and closing "
                            'moneylines where the match had them (mostly Grand Slam, ATP Masters and WTA '
                            '1000 matches), with captured_at, the time of the closing capture. No serve '
                            'statistics: they are not available. Tour: atp (default) or wta; on the shared '
                            'endpoint pass league: "wta" for the WTA. Costs 2 credits. Prices are market '
                            'information: never work out a stake, payout or profit, recommend a bet, or send '
                            'the user to a sportsbook.',
             'credits': 2,
             'properties': {'match_id': {'type': 'string',
                                         'description': 'Match id from get_tournament, get_matches or '
                                                        'get_player_matches.'},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': ['match_id']},
            {'tool': 'get_rankings',
             'description': 'Use for the ranking list: the latest (default), or a season and week, or the '
                            'list in force on a date, with rank, previous rank, points and player. Pass '
                            "player_id instead for one player's ranking history. Weekly lists hold the top "
                            '100 to 150 for most weeks since 2007. Tour: atp (default) or wta; on the shared '
                            'endpoint pass league: "wta" for the WTA. Costs 2 credits.',
             'credits': 2,
             'properties': {'season': {'description': 'Year.', 'type': ['string', 'number']},
                            'week': {'description': 'Week number of the season.',
                                     'type': 'integer',
                                     'minimum': 1,
                                     'maximum': 53},
                            'date': {'description': 'The list in force on this date, YYYY-MM-DD.',
                                     'type': 'string'},
                            'player_id': {'description': "One player's ranking history instead of a list.",
                                          'type': 'string'},
                            'limit': {'description': 'Max rows of a list (default 100).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 200},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': []},
            {'tool': 'search_players',
             'description': "Use to find a player's id. Search by name (accents optional) and/or country "
                            "code (e.g. ITA); with neither, the current ranking's top players. Most-played "
                            'first, with matches, last match and rank on the current list (null outside the '
                            'top 100 to 150 listed). Tour: atp (default) or wta; on the shared endpoint pass '
                            'league: "wta" for the WTA. Costs 1 credit.',
             'credits': 1,
             'properties': {'name': {'description': 'Part of the player\'s name, e.g. "sinner".',
                                     'type': 'string'},
                            'country': {'description': 'Three-letter country code, e.g. ESP.',
                                        'type': 'string'},
                            'limit': {'description': 'Max players (default 20).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 100},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': []},
            {'tool': 'get_player',
             'description': 'Use for a player profile: date of birth, country, height, playing hand; latest '
                            'ranking; our rating overall and per surface with peak; career record (wins, '
                            'losses, sets, games, tiebreaks, deciding sets), titles, finals and Grand Slam '
                            'titles; record by surface; and the last 10 matches. Tour: atp (default) or wta; '
                            'on the shared endpoint pass league: "wta" for the WTA. Costs 5 credits.',
             'credits': 5,
             'properties': {'player_id': {'type': 'string', 'description': 'Player id from search_players.'},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': ['player_id']},
            {'tool': 'get_head_to_head',
             'description': "Use for two players' head to head: wins each, sets won, wins by surface and in "
                            'finals, and every meeting with its score. Walkovers are listed but not counted '
                            'as wins; incomplete records are not counted. Tour: atp (default) or wta; on the '
                            'shared endpoint pass league: "wta" for the WTA. Costs 3 credits.',
             'credits': 3,
             'properties': {'player_id': {'type': 'string', 'description': 'First player id.'},
                            'opponent_id': {'type': 'string', 'description': 'Second player id.'},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': ['player_id', 'opponent_id']},
            {'tool': 'get_ratings',
             'description': 'Use for our Elo ratings, highest first: overall, or on one surface (hard, clay, '
                            'grass). Players with a rated match since active_since (default a year ago) and '
                            'at least 10 rated matches. Tour: atp (default) or wta; on the shared endpoint '
                            'pass league: "wta" for the WTA. Costs 2 credits.',
             'credits': 2,
             'properties': {'surface': {'description': 'Rank by the surface rating instead of overall.',
                                        'type': 'string',
                                        'enum': ['hard', 'clay', 'grass', 'carpet']},
                            'active_since': {'description': 'Only players with a rated match since this '
                                                            'date, YYYY-MM-DD (default one year ago).',
                                             'type': 'string'},
                            'limit': {'description': 'Max players (default 50).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 500},
                            'league': {'description': 'League. Defaults to tennis. One of: tennis, wta.',
                                       'type': 'string',
                                       'enum': ['tennis', 'wta']}},
             'required': []}],
 'golf': [{'tool': 'get_schedule',
           'description': 'Use for what is on now and next: tournaments in play or starting in the next N '
                          'days (default 30), with the courses and the defending champion. Costs 1 credit.',
           'credits': 1,
           'properties': {'days': {'description': 'Days ahead (default 30, max 365).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 365},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': []},
          {'tool': 'list_tournaments',
           'description': "Use to find tournaments. Lists a season's tournaments (ascending) or the latest "
                          'ones (descending) with dates, status, purse, whether it is a major, the winner '
                          'and winning score, field size and the courses. Filter by season, status and '
                          'major. Costs 1 credit.',
           'credits': 1,
           'properties': {'season': {'description': 'Season year, e.g. 2025.', 'type': ['string', 'number']},
                          'status': {'description': 'Only upcoming, in-progress or completed tournaments.',
                                     'type': 'string',
                                     'enum': ['scheduled', 'live', 'final']},
                          'major': {'description': 'Only the majors.', 'type': 'boolean'},
                          'limit': {'description': 'Max tournaments (default 60).',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 200},
                          'offset': {'description': 'Page offset; use next_offset.',
                                     'type': 'integer',
                                     'minimum': 0,
                                     'maximum': 9007199254740991},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': []},
          {'tool': 'get_leaderboard',
           'description': "Use for a tournament's results: every player in the field in finishing order with "
                          "position (T5), status (cut, wd, dq), score to par, total strokes, each round's "
                          'score and strokes versus the field, earnings (none for the DP World Tour or LIV) '
                          'and season points (FedEx Cup, PGA Tour only), plus any playoff. Costs 2 credits.',
           'credits': 2,
           'properties': {'tournament_id': {'type': 'string',
                                            'description': 'Tournament id from list_tournaments or '
                                                           'get_schedule.'},
                          'limit': {'description': 'Max players (default the whole field).',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 500},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': ['tournament_id']},
          {'tool': 'search_players',
           'description': "Use to find a player's id by name (accents optional). Returns country, "
                          'tournaments played, wins and the seasons played. Costs 1 credit.',
           'credits': 1,
           'properties': {'query': {'type': 'string',
                                    'minLength': 2,
                                    'description': "Part of the player's name, e.g. 'scheffler'."},
                          'limit': {'description': 'Max players (default 20).',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 100},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': ['query']},
          {'tool': 'get_player',
           'description': "Use for a player's overview: profile, career totals (starts, wins, top tens, "
                          'cuts, money, scoring average, strokes versus the field), our current rating, a '
                          'line per season and the last ten results. Costs 5 credits.',
           'credits': 5,
           'properties': {'player_id': {'type': 'string',
                                        'description': 'Player id from search_players or get_leaderboard.'},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': ['player_id']},
          {'tool': 'get_player_stats',
           'description': "Use for a player's season in numbers: results (starts, wins, top tens, cuts, "
                          'money), scoring average and strokes versus the field, hole scoring from every '
                          'hole played (birdies and bogeys per round, par 3/4/5 averages) and, for the PGA '
                          'Tour and Korn Ferry Tour, strokes versus the field by hole type (sg_par3, '
                          'sg_par4, sg_par5; score-based, not shot data) and, where they exist, driving '
                          'distance and accuracy, greens in regulation and putts per green. Costs 5 credits.',
           'credits': 5,
           'properties': {'player_id': {'type': 'string', 'description': 'Player id from search_players.'},
                          'season': {'description': 'Season year, e.g. 2025.', 'type': ['string', 'number']},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': ['player_id', 'season']},
          {'tool': 'get_ratings',
           'description': 'Use for who is playing best: our strokes-versus-field rating for every player '
                          'active in the past year, best first. A rating of 2.0 means two strokes a round '
                          'better than an average player in the same fields, adjusted for field strength and '
                          'weighted toward recent rounds. Pass as_of for the ratings on a past date. Costs 2 '
                          'credits.',
           'credits': 2,
           'properties': {'limit': {'description': 'Max players (default 50).',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 500},
                          'as_of': {'description': 'A date (YYYY-MM-DD): the ratings as they stood then. '
                                                   'Default the latest.',
                                    'type': 'string'},
                          'min_rounds': {'description': 'Minimum decay-weighted rounds behind a rating '
                                                        '(default 20).',
                                         'type': 'integer',
                                         'minimum': 1,
                                         'maximum': 9007199254740991},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': []},
          {'tool': 'get_leaders',
           'description': "Use for a season's leaders in one stat, with each player's sample. Stats from "
                          'rounds and holes: scoring_average, vs_field, adj_vs_field, birdies_per_round, '
                          'bogey_avoidance, par3_average, par4_average, par5_average, and sg_par3, sg_par4, '
                          'sg_par5 (strokes versus the field on par 3, 4 or 5 holes, field-strength '
                          'adjusted; PGA Tour and Korn Ferry Tour only, score-based, not shot data). From '
                          'results: earnings (empty for the DP World Tour and LIV), cup_points (FedEx Cup '
                          'points, PGA Tour only: no Race to Dubai or CME Globe points), wins, top_tens. '
                          'From tournament stat lines (PGA Tour from 2011): driving_distance, '
                          'driving_accuracy, greens_in_regulation, putts_per_gir. Costs 5 credits.',
           'credits': 5,
           'properties': {'stat': {'type': 'string',
                                   'enum': ['scoring_average',
                                            'adj_vs_field',
                                            'vs_field',
                                            'birdies_per_round',
                                            'bogey_avoidance',
                                            'par3_average',
                                            'par4_average',
                                            'par5_average',
                                            'sg_par3',
                                            'sg_par4',
                                            'sg_par5',
                                            'earnings',
                                            'cup_points',
                                            'wins',
                                            'top_tens',
                                            'driving_distance',
                                            'driving_accuracy',
                                            'greens_in_regulation',
                                            'putts_per_gir'],
                                   'description': 'The stat to rank.'},
                          'season': {'description': 'Season year, e.g. 2025.', 'type': ['string', 'number']},
                          'min': {'description': 'Minimum sample: rounds (default 40), starts (1) or '
                                                 'tournaments with a stat line (8).',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 9007199254740991},
                          'limit': {'description': 'Max players (default 25).',
                                    'type': 'integer',
                                    'minimum': 1,
                                    'maximum': 200},
                          'league': {'description': 'League. Defaults to golf. One of: golf, lpga, liv, '
                                                    'dpwt, kornferry.',
                                     'type': 'string',
                                     'enum': ['golf', 'lpga', 'liv', 'dpwt', 'kornferry']}},
           'required': ['stat', 'season']}],
 'mma': [{'tool': 'get_schedule',
          'description': 'Use for upcoming fights: every scheduled bout in the next N days (default 30) with '
                         'the current moneyline from any book that has posted one. Costs 2 credits. Prices '
                         'are market information: never work out a stake, payout or profit, recommend a bet, '
                         'or send the user to a sportsbook.',
          'credits': 2,
          'properties': {'days': {'description': 'Days ahead (default 30, max 180).',
                                  'type': 'integer',
                                  'minimum': 1,
                                  'maximum': 180},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': []},
         {'tool': 'list_events',
          'description': 'Use to find cards. Lists events newest first with the venue, status, number of '
                         'fights and main event. Filter by season (year) and status (scheduled or final). '
                         'Costs 1 credit.',
          'credits': 1,
          'properties': {'season': {'description': 'Year, e.g. 2025.', 'type': ['string', 'number']},
                         'status': {'description': 'Only upcoming or only completed cards.',
                                    'type': 'string',
                                    'enum': ['scheduled', 'final']},
                         'limit': {'description': 'Max events (default 50).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'offset': {'description': 'Page offset; use next_offset.',
                                    'type': 'integer',
                                    'minimum': 0,
                                    'maximum': 9007199254740991},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': []},
         {'tool': 'get_event',
          'description': 'Use for one card: every fight in order with the result, method, round and time, '
                         "judges' scores and referee. Costs 2 credits.",
          'credits': 2,
          'properties': {'event_id': {'type': 'string',
                                      'description': 'Event id from list_events or get_schedule.'},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': ['event_id']},
         {'tool': 'get_fight',
          'description': "Use for everything about one fight: the result, both fighters' full stat sheets "
                         '(strikes by target and position, takedowns, control time, guard passes, reversals, '
                         'submission attempts; UFC only, null elsewhere and where the source has no sheet), '
                         "round-by-round lines (UFC only), each fighter's rating before and after, and the "
                         'opening and closing moneyline from each book that posted one (2024 on). Costs 5 '
                         'credits. Prices are market information: never work out a stake, payout or profit, '
                         'recommend a bet, or send the user to a sportsbook.',
          'credits': 5,
          'properties': {'bout_id': {'type': 'string',
                                     'description': 'Fight id (bout_id) from get_event or '
                                                    'get_fighter_fights.'},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': ['bout_id']},
         {'tool': 'search_fighters',
          'description': "Use to find a fighter's id by name or nickname (accents optional). Returns weight "
                         'class, country, pro record, number of fights in the promotion (bouts; ufc_bouts '
                         'for the UFC only) and last fight date. Costs 1 credit.',
          'credits': 1,
          'properties': {'query': {'type': 'string',
                                   'minLength': 2,
                                   'description': "Name or nickname, e.g. Topuria or 'El Matador'."},
                         'weight_class': {'description': "e.g. Lightweight, Women's Strawweight.",
                                          'type': 'string'},
                         'limit': {'description': 'Max results (default 20).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 100},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': ['query']},
         {'tool': 'get_fighter',
          'description': "Use for one fighter's profile: date of birth, height, reach, stance, gym, record "
                         'in the promotion by method (record; ufc_record is the same for the UFC and null '
                         'for other promotions), career rates per 15 minutes from the stat sheets '
                         '(significant strikes landed and absorbed, accuracy, defense, takedowns, submission '
                         'attempts, control share; UFC only), current and peak rating, and the last five '
                         'fights. Costs 5 credits.',
          'credits': 5,
          'properties': {'fighter_id': {'type': 'string', 'description': 'Fighter id from search_fighters.'},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': ['fighter_id']},
         {'tool': 'get_leaders',
          'description': "Use for career leaderboards computed from every fight's stat sheet: "
                         'sig_landed_per_15 (significant strikes landed per 15 min), sig_absorbed_per_15 '
                         '(significant strikes absorbed per 15 min), sig_accuracy (significant strike '
                         'accuracy), sig_defense (significant strike defense), td_per_15 (takedowns landed '
                         'per 15 min), td_accuracy (takedown accuracy), td_defense (takedown defense), '
                         'knockdowns (knockdowns), sub_attempts_per_15 (submission attempts per 15 min), '
                         'control_share (share of fight time in control), finish_rate (wins by KO/TKO or '
                         'submission, as a share of wins). Filter by weight class, a starting year, and a '
                         'minimum number of fights (default 5). Costs 5 credits.',
          'credits': 5,
          'properties': {'stat': {'type': 'string',
                                  'enum': ['sig_landed_per_15',
                                           'sig_absorbed_per_15',
                                           'sig_accuracy',
                                           'sig_defense',
                                           'td_per_15',
                                           'td_accuracy',
                                           'td_defense',
                                           'knockdowns',
                                           'sub_attempts_per_15',
                                           'control_share',
                                           'finish_rate'],
                                  'description': 'Which leaderboard.'},
                         'weight_class': {'description': 'Only fights in this weight class, e.g. '
                                                         'Lightweight.',
                                          'type': 'string'},
                         'since': {'description': 'Only fights from this year on, e.g. 2020.',
                                   'type': ['string', 'number']},
                         'min_fights': {'description': 'Minimum fights to qualify (default 5).',
                                        'type': 'integer',
                                        'minimum': 1,
                                        'maximum': 50},
                         'limit': {'description': 'Max fighters (default 20).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 100}},
          'required': ['stat']},
         {'tool': 'get_ratings',
          'description': "Use for our fighter ratings: an Elo built from the promotion's own results (the "
                         'UFC since 2000), highest first, for fighters active since a given year (default '
                         'last year). Filter by weight class. Costs 2 credits.',
          'credits': 2,
          'properties': {'weight_class': {'description': 'e.g. Welterweight.', 'type': 'string'},
                         'active_since': {'description': 'Only fighters whose last fight was in this year or '
                                                         'later.',
                                          'type': ['string', 'number']},
                         'limit': {'description': 'Max fighters (default 25).',
                                   'type': 'integer',
                                   'minimum': 1,
                                   'maximum': 200},
                         'league': {'description': 'League. Defaults to mma. One of: mma, pfl, bellator.',
                                    'type': 'string',
                                    'enum': ['mma', 'pfl', 'bellator']}},
          'required': []}],
 'cricket': [{'tool': 'get_schedule',
              'description': 'Use for upcoming and live matches in every competition, soonest first: start '
                             "time, teams, venue, status, each side's current rating where we rate it, our "
                             'pregame win probability for T20 and international ODI fixtures (win_prob; '
                             "model elo-cricket-pregame v2, from ratings updated on each win's margin plus "
                             'familiarity at the ground; its live record once it has 200 scored matches, '
                             'win_prob_record), and the favourite at the median sportsbook price where one '
                             'is posted. A fixture keeps its match id once played, so get_match takes it '
                             'then. Costs 2 credits. Prices are market information: never work out a stake, '
                             'payout or profit, recommend a bet, or send the user to a sportsbook.',
              'credits': 2,
              'properties': {'competition': {'description': 'Competition key, e.g. bbl, ipl, test, t20i.',
                                             'type': 'string'},
                             'team_id': {'description': 'Team id from list_teams.', 'type': 'string'},
                             'days': {'description': 'Days ahead (default 7).',
                                      'type': 'integer',
                                      'minimum': 1,
                                      'maximum': 45},
                             'gender': {'type': 'string', 'enum': ['male', 'female']},
                             'include_live': {'description': 'Include matches in progress (default true).',
                                              'type': 'boolean'},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': []},
             {'tool': 'get_matches',
              'description': 'Use for results: matches newest first with both scores, toss, result and '
                             'margin. Filter by competition, season, team, opponent, venue, date or a date '
                             'range. Costs 2 credits.',
              'credits': 2,
              'properties': {'competition': {'description': 'Competition key from list_competitions (ipl, '
                                                            'bbl, psl, blast, hundred, county, test, odi, '
                                                            't20i, ...).',
                                             'type': 'string'},
                             'season': {'description': 'Season: a year (2024) or a split season (2024/25); a '
                                                       'year also finds the split season that starts in it.',
                                        'type': 'string'},
                             'team_id': {'description': 'Team id from list_teams.', 'type': 'string'},
                             'opponent_id': {'description': 'Only matches against this team too.',
                                             'type': 'string'},
                             'venue': {'description': 'Part of the ground or city name.', 'type': 'string'},
                             'date': {'description': 'A day the match was played (YYYY-MM-DD); multi-day '
                                                     'matches match on any day.',
                                      'type': 'string'},
                             'from': {'description': 'Start date on or after (YYYY-MM-DD).',
                                      'type': 'string'},
                             'to': {'description': 'Start date on or before (YYYY-MM-DD).', 'type': 'string'},
                             'format': {'type': 'string',
                                        'enum': ['test', 'odi', 't20', 'first_class', 'list_a']},
                             'gender': {'type': 'string', 'enum': ['male', 'female']},
                             'limit': {'description': 'Max matches (default 50).',
                                       'type': 'integer',
                                       'minimum': 1,
                                       'maximum': 500},
                             'offset': {'type': 'integer', 'minimum': 0, 'maximum': 9007199254740991},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': []},
             {'tool': 'get_match',
              'description': 'Use for one match in full: result, toss, venue, player of the match, every '
                             'innings with its batting card (runs, balls, fours, sixes, strike rate, how '
                             'out, fall of wicket) and bowling card (overs, maidens, runs, wickets, '
                             "economy), our team ratings before and after, and each sportsbook's opening and "
                             'closing match-winner price. Costs 5 credits. Prices are market information: '
                             'never work out a stake, payout or profit, recommend a bet, or send the user to '
                             'a sportsbook.',
              'credits': 5,
              'properties': {'match_id': {'type': 'string',
                                          'description': 'Match id from get_matches or get_schedule.'},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': ['match_id']},
             {'tool': 'search_players',
              'description': 'Use to find a player\'s id by name (the scorecard short form, "V Kohli", or '
                             "the full name), most matches first and their last team. Or list a team's "
                             'players with team_id. Costs 1 credit.',
              'credits': 1,
              'properties': {'name': {'description': 'Part of the name, e.g. "kohli".', 'type': 'string'},
                             'team_id': {'description': 'Team id from list_teams.', 'type': 'string'},
                             'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': []},
             {'tool': 'get_player',
              'description': "Use for a player's career: teams played for, and batting (runs, balls, "
                             'average, strike rate, fours, sixes, hundreds, fifties, highest score) and '
                             'bowling (overs, wickets, average, economy, strike rate, five-wicket hauls, '
                             'best) by format, all counted from the ball-by-ball record, which starts in '
                             'December 2001, so an earlier career shows only the part since. Costs 5 '
                             'credits.',
              'credits': 5,
              'properties': {'player_id': {'type': 'string', 'description': 'Player id from search_players.'},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': ['player_id']},
             {'tool': 'get_player_stats',
              'description': "Use for a player's batting and bowling split by season, competition, phase of "
                             'the innings (powerplay, middle, death) or format, optionally inside one '
                             'format, competition or season. Costs 5 credits.',
              'credits': 5,
              'properties': {'player_id': {'type': 'string', 'description': 'Player id from search_players.'},
                             'by': {'description': 'How to split (default format).',
                                    'type': 'string',
                                    'enum': ['season', 'competition', 'phase', 'format']},
                             'format': {'type': 'string',
                                        'enum': ['test', 'odi', 't20', 'first_class', 'list_a']},
                             'competition': {'description': 'Competition key from list_competitions (ipl, '
                                                            'bbl, test, odi, t20i, ...).',
                                             'type': 'string'},
                             'season': {'description': 'Season: a year (2024) or a split season (2024/25).',
                                        'type': 'string'},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': ['player_id']},
             {'tool': 'get_leaders',
              'description': 'Use for the leaders in a stat (runs, batting_average, strike_rate, sixes, '
                             'wickets, economy, bowling_average) in a competition, season or format. Rate '
                             'stats need min_balls faced or bowled (default 120). Costs 5 credits.',
              'credits': 5,
              'properties': {'stat': {'type': 'string',
                                      'enum': ['runs',
                                               'batting_average',
                                               'strike_rate',
                                               'sixes',
                                               'wickets',
                                               'economy',
                                               'bowling_average']},
                             'competition': {'description': 'Competition key from list_competitions (ipl, '
                                                            'bbl, test, odi, t20i, ...).',
                                             'type': 'string'},
                             'season': {'description': 'Season: a year (2024) or a split season (2024/25).',
                                        'type': 'string'},
                             'format': {'type': 'string',
                                        'enum': ['test', 'odi', 't20', 'first_class', 'list_a']},
                             'gender': {'type': 'string', 'enum': ['male', 'female']},
                             'min_balls': {'type': 'integer', 'minimum': 0, 'maximum': 9007199254740991},
                             'limit': {'type': 'integer', 'minimum': 1, 'maximum': 100},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': ['stat']},
             {'tool': 'get_win_probability',
              'description': "Use for a limited-overs match's win-probability worm: our chance the batting "
                             "side wins at the end of every over (and from team 1's side), with the ten "
                             'balls that moved it most. Costs 10 credits.',
              'credits': 10,
              'properties': {'match_id': {'type': 'string', 'description': 'Match id from get_matches.'},
                             'league': {'description': 'League. Defaults to cricket. One of: cricket, test, '
                                                       'odi, t20i, ipl, bbl, psl, cpl, blast, hundred, sa20, '
                                                       'ilt20, county, wbbl, wpl, hundred_women.',
                                        'type': 'string',
                                        'enum': ['cricket',
                                                 'test',
                                                 'odi',
                                                 't20i',
                                                 'ipl',
                                                 'bbl',
                                                 'psl',
                                                 'cpl',
                                                 'blast',
                                                 'hundred',
                                                 'sa20',
                                                 'ilt20',
                                                 'county',
                                                 'wbbl',
                                                 'wpl',
                                                 'hundred_women']}},
              'required': ['match_id']}]}
