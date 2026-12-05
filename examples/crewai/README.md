# CrewAI with SportsDataHQ

Two ways to give a CrewAI agent SportsDataHQ data. Both need a free key from <https://app.sportsdatahq.com/signup>.

## 1. Wrap the LangChain tools

CrewAI accepts LangChain tools. `crew_langchain.py` loads the curated NBA and NHL tools from `langchain-sportsdatahq`.

```bash
pip install crewai langchain-sportsdatahq
export SDHQ_API_KEY=sk_sdhq_...
python crew_langchain.py
```

## 2. Hosted MCP server

`crew_mcp.py` connects to a hosted MCP server with `crewai-tools[mcp]`, which exposes every tool of that brand (here DunkAPI for the NBA).

```bash
pip install "crewai-tools[mcp]"
export DUNKAPI_API_KEY=...
python crew_mcp.py
```

Data only. Prices are market information; the agents here describe the data and do not recommend wagers.
