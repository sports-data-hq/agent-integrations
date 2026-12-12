// One question, answered with the NBA route's tools. Set SDHQ_API_KEY and a model id in MODEL
// (an AI Gateway id such as "provider/model-name", with AI_GATEWAY_API_KEY set).
//   node ask.mjs "Which NBA team has the best record, and what is its average margin?"
import { generateText, isStepCount } from "ai"
import { createMCPClient } from "@ai-sdk/mcp"

const question = process.argv.slice(2).join(" ") || "Which NBA team has the best record, and what is its average margin?"

const mcp = await createMCPClient({
  transport: {
    type: "http",
    url: "https://mcp.sportsdatahq.com/mcp/nba",
    headers: { "x-api-key": process.env.SDHQ_API_KEY },
  },
})

try {
  const { text, steps } = await generateText({
    model: process.env.MODEL,
    tools: await mcp.tools(),
    // Caps the tool loop, and with it the credits one question can spend.
    stopWhen: isStepCount(5),
    system:
      "Answer with numbers from the basketball tools, never from memory. Say which tool you used. " +
      "Odds are market information: describe them, do not recommend wagers.",
    prompt: question,
  })
  console.log("tools called:", steps.flatMap((s) => s.toolCalls.map((c) => c.toolName)).join(", ") || "none")
  console.log(text)
} finally {
  await mcp.close()
}
