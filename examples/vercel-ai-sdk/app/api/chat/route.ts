// Next.js App Router route handler: a chat endpoint that streams answers built on SportsDataHQ tools.
// The key stays on the server (SDHQ_API_KEY); each request opens its own MCP client and closes it when the stream ends.
import { convertToModelMessages, isStepCount, streamText, type UIMessage } from "ai"
import { createMCPClient } from "@ai-sdk/mcp"

export const maxDuration = 60

// Leave expensive tools out of a general chat: play-by-play, shot charts and line movement cost 10 to 25 credits a call.
const SKIP = new Set(["get_plays", "get_shot_chart", "get_line_movement", "get_prop_movement"])

export async function POST(req: Request) {
  const { messages }: { messages: UIMessage[] } = await req.json()

  const mcp = await createMCPClient({
    transport: {
      type: "http",
      url: "https://mcp.sportsdatahq.com/mcp/nba",
      headers: { "x-api-key": process.env.SDHQ_API_KEY! },
    },
  })
  const all = await mcp.tools()
  const tools = Object.fromEntries(Object.entries(all).filter(([name]) => !SKIP.has(name)))
  const close = () => mcp.close()

  const result = streamText({
    model: process.env.MODEL!,
    tools,
    stopWhen: isStepCount(5),
    system: "Answer with numbers from the basketball tools, never from memory. Odds are market information, not advice.",
    messages: await convertToModelMessages(messages),
    onEnd: close,
    onError: close,
    onAbort: close,
  })
  return result.toUIMessageStreamResponse()
}
