# LZB-Dashboard-Web — API Documentation

## POST /api/chat

Sends a message to an AWS Bedrock agent and streams the response back.

### Request

**Content-Type:** `application/json`

```json
{
  "sessionId": "string — unique session identifier for conversation continuity",
  "message": "string — user's message to the AI agent"
}
```

### Response

**Content-Type:** `text/event-stream` (streaming)

The response is streamed as Server-Sent Events. Each chunk contains a portion of the AI-generated text response.

### Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `AWS_REGION` | Yes | AWS region (default: us-east-1) |
| `AWS_ACCESS_KEY_ID` | Yes | AWS access key with Bedrock permissions |
| `AWS_SECRET_ACCESS_KEY` | Yes | AWS secret access key |
| `BEDROCK_AGENT_ID` | Yes | The Bedrock agent ID to invoke |
| `BEDROCK_AGENT_ALIAS_ID` | Yes | The Bedrock agent alias ID |

### How It Works

1. The route receives a session ID and message
2. Prepends the current date to the message: `[Date: YYYY-MM-DD] <message>`
3. Calls `InvokeAgentCommand` on the Bedrock Agent Runtime client
4. Streams the response chunks back as text

### Tech Stack
- Next.js App Router (route handler)
- @aws-sdk/client-bedrock-agent-runtime
- Server-Sent Events for streaming responses

### Auth
None — the endpoint is publicly accessible.
