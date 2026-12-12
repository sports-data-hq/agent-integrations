# OpenAI Agents SDK and Responses API with SportsDataHQ

Three scripts on the hosted SportsDataHQ MCP server (`https://mcp.sportsdatahq.com/mcp`). All need a free key from <https://app.sportsdatahq.com/signup> (1,000 credits a month, no card).

| Script | What it shows | Needs an OpenAI key |
| --- | --- | --- |
| `check_connection.py` | Connect with `MCPServerStreamableHttp`, list tools, one `run_tool` call (2 credits) | No |
| `agent_mcp.py` | An `Agent` with the server in `mcp_servers`; your process holds the connection and the `x-api-key` header | Yes |
| `responses_mcp.py` | The Responses API remote MCP tool; OpenAI connects for you, the key goes in `authorization` | Yes |

```bash
pip install openai-agents
export SDHQ_API_KEY=sk_sdhq_...
python check_connection.py
export OPENAI_API_KEY=...
python agent_mcp.py "Show the Premier League top four and their goal difference."
```

## Which URL

- `https://mcp.sportsdatahq.com/mcp`: four tools that reach every sport (`list_sports`, `find_tool`, `describe_tool`, `run_tool`). Small context, any sport. The discovery tools are free; `run_tool` costs what the tool it runs costs.
- `https://mcp.sportsdatahq.com/mcp/<sport>` (`nhl`, `nfl`, `nba`, `mlb`, `soccer`, `tennis`, `golf`, `mma`, `cricket`): that sport's tools by name. With the Responses API, `allowed_tools` then picks the ones you want.

## Checked

Dec 11 2026, `openai-agents` 0.27.0: `check_connection.py` listed the four hub tools and returned the Premier League table through `run_tool`. The two model scripts were not run here (no OpenAI key on the test machine); the full walkthrough, with what each Responses API field does, is at <https://sportsdatahq.com/mcp/openai-agents-sports-data-mcp>.

Data only. Odds are market information; nothing here recommends wagers.
