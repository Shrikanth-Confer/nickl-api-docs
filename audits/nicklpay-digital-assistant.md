# nicklpay-digital-assistant — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/nicklpay-digital-assistant
- **Stack:** React 19 (Create React App 5.0.1), JavaScript/JSX, AWS Bedrock Agent Runtime SDK
- **Auth:** AWS IAM credentials (access key + secret key) passed via environment variables to the AWS SDK. No user-level authentication; the app is a frontend-only chatbot widget.
- **Scanned:** 2026-07-07

## Endpoints

**No HTTP API endpoints exist in this repository.**

This is a purely frontend React application with no server, no Express/Next.js API routes, no serverless functions, and no backend controllers. The repository contains no server-side code whatsoever.

### External Service Integration (Not an HTTP Endpoint)

#### AWS Bedrock Agent Runtime — `InvokeAgentCommand`
- **Purpose:** Sends user chat messages to an AWS Bedrock Agent for AI-powered responses. This is the core functionality of the chatbot — it is an SDK call, not a custom HTTP endpoint.
- **File:** `src/services/bedrockService.js`
- **SDK:** `@aws-sdk/client-bedrock-agent-runtime` (v3.810.0)
- **Auth:** AWS IAM credentials (`REACT_APP_AWS_ACCESS_KEY_ID`, `REACT_APP_AWS_SECRET_ACCESS_KEY`) configured in `src/config/aws-config.js` with region `us-east-1`.
- **Parameters:**
  - `agentId` — string, hardcoded as `"BZTZHMNTWR"` in `Chat.jsx`
  - `agentAliasId` — string, hardcoded as `"AE1WWPLJ7T"` in `bedrockService.js`
  - `sessionId` — string, auto-generated per chat session (`session-{timestamp}-{random}`)
  - `inputText` — string, formatted as `[Date: YYYY-MM-DD] [Company ID: {companyId}] {userMessage}` (company ID prefix omitted if `default` or null)
- **Response Shape:**
  ```json
  {
    "text": "string — cleaned AI response text with <chart> tags and presigned URLs stripped",
    "chartData": "object|null — JSON parsed from <chart>...</chart> tags in the response",
    "presignedUrls": "string[] — URLs matching prefix 'https://pyromart-client-report' extracted from response"
  }
  ```
- **Notes:** The AWS credentials are exposed client-side via `REACT_APP_*` environment variables, which means they are embedded in the built JavaScript bundle. This is a significant security concern — anyone with access to the deployed app can extract these credentials.

### Iframe postMessage Communication (Not an HTTP Endpoint)

#### `window.postMessage` — `SET_COMPANY_ID`
- **Purpose:** Receives a `companyId` from the parent window when the app is embedded as an iframe, enabling multi-tenant context.
- **File:** `src/context/CompanyContext.js`
- **Auth:** Origin validation via `src/config/security-config.js` — checks against `ALLOWED_ORIGINS` (production: `pyromart.com`, `uat.pyromart.com`, `www.pyromart.com`; development: localhost ports + production origins).
- **Message Format (inbound):**
  ```json
  { "type": "SET_COMPANY_ID", "companyId": "string" }
  ```
- **Message Format (acknowledgment, outbound):**
  ```json
  { "type": "COMPANY_ID_RECEIVED", "companyId": "string" }
  ```
- **Message Format (ready signal, outbound):**
  ```json
  { "type": "IFRAME_READY" }
  ```
- **Notes:** When not in an iframe, `companyId` defaults to `"default"`. Origin validation allows `null`/`file://` origins in development mode. The `IFRAME_READY` message is sent with `'*'` as target origin (no origin restriction).

## Notes

1. **No backend exists.** This repository is a client-side-only React SPA. There are zero HTTP API endpoints, no server files, no route handlers, no Express/Koa/Fastify/Next.js API routes, no serverless functions, and no Lambda handlers.

2. **Security concern — AWS credentials in frontend bundle.** The AWS access key and secret key are passed to the AWS SDK via `REACT_APP_*` environment variables. In Create React App, all `REACT_APP_*` variables are inlined into the built JavaScript, meaning the credentials are exposed to any user who inspects the deployed site. This should be replaced with a backend proxy or AWS Cognito authenticated temporary credentials.

3. **Hardcoded AWS resource IDs.** The Bedrock `agentId` (`BZTZHMNTWR`) and `agentAliasId` (`AE1WWPLJ7T`) are hardcoded in source. Moving these to environment variables would improve configurability.

4. **No CORS configuration in the repo.** The README mentions "Proper CORS configuration" but there is no server-side CORS code — this likely refers to AWS Bedrock's built-in handling or is aspirational.

5. **No input validation or sanitization** on user chat messages before sending to Bedrock. The `inputText` is constructed via simple string concatenation, which could be a prompt injection vector (though Bedrock agents have their own guardrails).

6. **Presigned URL extraction** relies on a hardcoded prefix `https://pyromart-client-report` — this suggests an external S3/CloudFront presigned URL system exists elsewhere, not in this repo.