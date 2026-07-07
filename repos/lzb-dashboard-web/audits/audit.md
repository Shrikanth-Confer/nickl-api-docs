# LZB-Dashboard-Web — Repository Audit

## Overview
- **Repo:** pyromartinc/LZB-Dashboard-Web
- **Size:** 20 MB
- **Created:** 2026-02-26
- **API Endpoints:** 1
- **Framework:** Next.js

## Findings

Next.js web application for the La-Z-Boy sales dashboard with a single AI chat endpoint.

### Endpoints
| Method | Path | Handler | Description |
|--------|------|---------|-------------|
| POST | `/api/chat` | route.ts | AWS Bedrock agent chat (streaming response) |

### POST /api/chat
**Request Body:**
```json
{
  "sessionId": "string",
  "message": "string"
}
```

**Response:** Streaming text from AWS Bedrock agent

### Tech Stack
- Next.js (App Router)
- @aws-sdk/client-bedrock-agent-runtime
- AWS credentials via environment variables

### Environment Variables
- `AWS_REGION` — AWS region (default: us-east-1)
- `AWS_ACCESS_KEY_ID` — AWS access key
- `AWS_SECRET_ACCESS_KEY` — AWS secret key
- `BEDROCK_AGENT_ID` — Bedrock agent ID
- `BEDROCK_AGENT_ALIAS_ID` — Bedrock agent alias ID

## Verdict
Single endpoint. Simple AI chat integration with AWS Bedrock.
