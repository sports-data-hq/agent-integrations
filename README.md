# SportsDataHQ agent integrations

[![ci](https://github.com/sports-data-hq/agent-integrations/actions/workflows/ci.yml/badge.svg)](https://github.com/sports-data-hq/agent-integrations/actions/workflows/ci.yml)
![tools](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsports-data-hq%2Fagent-integrations%2Fmain%2Fbadges%2Ftools.json)
![sports](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsports-data-hq%2Fagent-integrations%2Fmain%2Fbadges%2Fsports.json)
![examples](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fsports-data-hq%2Fagent-integrations%2Fmain%2Fbadges%2Fexamples.json)
[![License: MIT](https://img.shields.io/github/license/sports-data-hq/agent-integrations?color=1f5f4a)](LICENSE)

Tool integrations that put [SportsDataHQ](https://sportsdatahq.com/) sports data (NBA, NFL, NHL, MLB, soccer, tennis, golf, MMA, cricket) in front of agent frameworks. Data only: sportsbook prices are labeled market information, and nothing here picks winners, sizes stakes or links to sportsbooks.

| Path | What |
| --- | --- |
| `packages/langchain-sportsdatahq` | LangChain toolkit, 76 curated tools (8 to 9 per sport), with [runnable examples](packages/langchain-sportsdatahq/examples) |
| `packages/llama-index-tools-sportsdatahq` | LlamaIndex `BaseToolSpec`, same tools, with [runnable examples](packages/llama-index-tools-sportsdatahq/examples) |
| `examples/crewai` | CrewAI crews using the LangChain tools or a hosted MCP server |
| `examples/langchain` | Loading a hosted MCP server with `langchain-mcp-adapters` |
| `examples/openai-agents` | OpenAI Agents SDK (`MCPServerStreamableHttp`) and the Responses API remote MCP tool |
| `examples/vercel-ai-sdk` | Vercel AI SDK: `createMCPClient` with `generateText`, and a Next.js chat route with `streamText` |
| `examples/n8n` | n8n: importable HTTP Request workflow, community node and AI Agent with the MCP Client Tool |
| `drafts/docker-mcp-registry` | Docker MCP Catalog entries for the nine hosted servers (draft) |
| `scripts/build_tool_specs.py` | Builds each package's `_specs.py` from the OpenAPI documents |
| `scripts/readme_tables.py` | Prints the tool and credit table used in the package READMEs |

Both packages call the API through the `sportsdatahq` Python client, so retries, key handling and routing (one `sk_sdhq_` key for every sport, or a brand key per sport) are not reimplemented.

## Examples are tested

Every script under each package's `examples/` has a smoke test that runs it against a fake HTTP transport (no network, no key), and the framework examples under `examples/` are compiled on every push. The badge counts above are generated from the code by `scripts/badges.py`, and CI fails if they drift. The `ci` workflow runs on Python 3.10 and 3.12.

## Used by

Built something with these packages? Open a pull request that adds a line here with a link. See who depends on the repo on the [dependents page](https://github.com/sports-data-hq/agent-integrations/network/dependents).

No outside projects are listed yet.
