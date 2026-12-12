// Connect, list the NBA route's tools and call get_standings once, without a model. Costs 2 credits.
import { createMCPClient } from "@ai-sdk/mcp"

const mcp = await createMCPClient({
  transport: {
    type: "http",
    url: "https://mcp.sportsdatahq.com/mcp/nba",
    headers: { "x-api-key": process.env.SDHQ_API_KEY },
  },
})

try {
  const tools = await mcp.tools()
  console.log(Object.keys(tools).length, "tools:", Object.keys(tools).slice(0, 8).join(", "), "...")
  const result = await tools.get_standings.execute({ season: 2026 }, { toolCallId: "check", messages: [] })
  console.log(result.content[0].text.slice(0, 200))
} finally {
  await mcp.close()
}
