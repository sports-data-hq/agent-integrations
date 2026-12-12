# SportsDataHQ agent integrations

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
