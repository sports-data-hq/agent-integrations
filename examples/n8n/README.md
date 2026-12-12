# n8n with SportsDataHQ

Three ways in, all on one key from <https://app.sportsdatahq.com/signup> (1,000 credits a month, no card). Walkthrough: <https://sportsdatahq.com/mcp/n8n-sports-data-mcp-workflows>.

## 1. Community node (scheduled workflows)

Settings, Community Nodes, Install: `n8n-nodes-sportsdatahq`. Pick a sport and a tool; each row of the answer becomes an item. Source and examples: <https://github.com/sports-data-hq/n8n-nodes-sportsdatahq>.

## 2. HTTP Request node (any n8n)

`nba-schedule-http.json` is an importable workflow: a daily trigger, `POST https://api.sportsdatahq.com/v1/nba/get_schedule` with an `x-api-key` header (2 credits), and a Code node that turns the answer into one item per game. Import it (Workflows, Import from File), replace `YOUR_API_KEY`, or better, move the header into a Header Auth credential, and add your own Slack, Sheets or database node at the end.

## 3. AI Agent with the MCP Client Tool

1. Add an **AI Agent** node and a chat model.
2. Add an **MCP Client Tool** as a tool of the agent.
3. Endpoint: `https://mcp.sportsdatahq.com/mcp/nba` (one sport's tools) or `https://mcp.sportsdatahq.com/mcp` (four tools for every sport).
4. Transport, where your version asks: **HTTP Streamable**.
5. Authentication: a generic header credential, name `x-api-key`, value your key.
6. Tools to Include: **Selected**, to keep expensive tools (play-by-play, line movement) away from the agent.

## Checked

Dec 11 2026: the workflow's HTTP call and Code node logic ran against the live API (56 games for the coming week, 2 credits), and the JSON's connections all point at real nodes. The workflow was not imported into a running n8n for this check.

Data only. Odds are market information; nothing here recommends wagers.
