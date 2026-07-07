# GalaxyDash — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/GalaxyDash
- **Stack:** Express 5 + TypeScript (backend), React 18 SPA + Vite (frontend), Netlify serverless deployment option via `serverless-http`
- **Auth:** None — no authentication middleware is configured on any endpoint. CORS is wide-open (`cors()` with no options).
- **Scanned:** 2026-07-07

## Endpoints

### GET /api/ping
- **Purpose:** Simple health-check / connectivity probe. Returns a configurable ping message.
- **Auth:** None
- **Params:**
  - Query: none
  - Body: none
  - Path: none
- **Response:** `200 OK`
  ```json
  { "message": "ping pong" }
  ```
  The `message` value comes from `process.env.PING_MESSAGE`, defaulting to `"ping"` if unset. The `.env` file sets it to `"ping pong"`.

---

### GET /api/demo
- **Purpose:** Demo / boilerplate endpoint showing the Express route handler pattern. Used by the frontend `Index.tsx` page on load to verify the server is reachable.
- **Auth:** None
- **Params:**
  - Query: none
  - Body: none
  - Path: none
- **Response:** `200 OK`
  ```json
  { "message": "Hello from Express server" }
  ```
  Response type is `DemoResponse` (defined in `shared/api.ts`): `{ message: string }`.

---

### GET * (catch-all SPA fallback)
- **Purpose:** Serves `index.html` for all non-API routes to support React Router SPA routing. Only active in the production Node server (`server/node-build.ts`), not in the Netlify serverless deployment.
- **Auth:** None
- **Params:**
  - Path: any path not starting with `/api/` or `/health`
- **Response:**
  - For non-API paths: `200 OK` — `index.html` (the built SPA)
  - For unmatched `/api/*` or `/health` paths: `404` — `{ "error": "API endpoint not found" }`

## Notes

1. **No authentication on any endpoint.** The Express app applies `cors()` (open to all origins) and `express.json()` / `express.urlencoded()` body parsers, but no auth middleware (no JWT, session, API key, or bearer token checks). This is acceptable for a starter template but should be addressed before production use with sensitive data.

2. **CORS is wide open.** `cors()` is called with no configuration, meaning all origins are allowed. This is permissive and should be tightened for production.

3. **Only 2 real API endpoints exist.** The app is primarily a frontend SPA (financial reporting dashboard with hardcoded mock data). The two endpoints (`/api/ping` and `/api/demo`) are boilerplate from the "Fusion Starter" template and serve no business logic purpose.

4. **No CRUD / business-logic endpoints.** The `FinancialReport` component uses entirely client-side hardcoded data (`locationsConfig` object with static financial figures). There are no endpoints for creating, reading, updating, or deleting financial data on the server.

5. **Dual deployment modes:**
   - **Node server** (`server/node-build.ts`): Full Express app serving both SPA static files and API routes on a single port (default 3000 in production, 8080 in dev via Vite middleware).
   - **Netlify serverless** (`netlify/functions/api.ts`): Express app wrapped with `serverless-http`. The `netlify.toml` redirect rule sends `/api/*` to the serverless function. SPA static files are served from `dist/spa`.

6. **No input validation.** Neither endpoint accepts any parameters, so validation is moot for the current code. However, the project includes `zod` as a dependency, suggesting the intent to add validation when real endpoints are introduced.

7. **No rate limiting** or other protective middleware is configured.