# Vercel AI SDK with SportsDataHQ

`@ai-sdk/mcp` turns the hosted SportsDataHQ MCP server into AI SDK tools for `generateText` and `streamText`. Free key: <https://app.sportsdatahq.com/signup> (1,000 credits a month, no card).

| File | What |
| --- | --- |
| `check-connection.mjs` | Connect to the NBA route, list tools, call `get_standings` once (2 credits). No model needed |
| `ask.mjs` | One question through `generateText` with `stopWhen: isStepCount(5)` |
| `app/api/chat/route.ts` | Next.js App Router chat endpoint: `streamText`, a per-request MCP client closed when the stream ends, expensive tools filtered out |

```bash
npm install
export SDHQ_API_KEY=sk_sdhq_...
npm run check
export MODEL=provider/model-name   # an AI Gateway model id, with AI_GATEWAY_API_KEY set
npm run ask -- "Which NBA team has the best record, and what is its average margin?"
```

For the route, copy `app/api/chat/route.ts` into a Next.js app, set `SDHQ_API_KEY` and `MODEL` on the server, and point a `useChat` UI at `/api/chat`. The key never reaches the browser.

## Routes

- `https://mcp.sportsdatahq.com/mcp/<sport>`: that sport's tools by name (`nhl`, `nfl`, `nba`, `mlb`, `soccer`, `tennis`, `golf`, `mma`, `cricket`).
- `https://mcp.sportsdatahq.com/mcp`: four tools for every sport (`list_sports`, `find_tool`, `describe_tool`, `run_tool`).

Tool names repeat across sports (every sport has `get_standings`), so use the root rather than merging two sport routes into one `tools` object.

## Checked

Dec 11 2026 with `ai` 7.1.5 and `@ai-sdk/mcp` 2.0.115: `check-connection.mjs` listed 34 NBA tools and returned live standings. `ask.mjs` and `route.ts` ran with the SDK's mock language model in place of a real one (it called `get_standings`, got live data back, then answered), and `route.ts` type-checks under `tsc --strict`. Walkthrough: <https://sportsdatahq.com/mcp/vercel-ai-sdk-sports-data-mcp>.

Data only. Odds are market information; nothing here recommends wagers.
