# builder-quantum-haven — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/builder-quantum-haven
- **Package name:** fusion-starter
- **Stack:** Express 5 + TypeScript (server), React 18 + Vite (client), serverless-http (Netlify functions)
- **Auth:** None — no authentication middleware is configured on any endpoint
- **Scanned:** 2026-07-07

## Endpoints

### GET /api/ping
- **Purpose:** Health-check / ping endpoint. Returns a configurable message from the `PING_MESSAGE` env var (defaults to `"ping"`).
- **Auth:** None
- **Params:** None (no query, body, or path params)
- **Response:** `200 OK`
  ```json
  { "message": "ping" }
  ```
  Or when `PING_MESSAGE` is set (e.g. `"ping pong"`):
  ```json
  { "message": "ping pong" }
  ```

### GET /api/demo
- **Purpose:** Demo/example endpoint. Returns a static greeting from the Express server. Used as a scaffold for building real API routes.
- **Auth:** None
- **Params:** None (no query, body, or path params)
- **Response:** `200 OK`
  ```json
  { "message": "Hello from Express server" }
  ```
  Response type is defined in `shared/api.ts` as `DemoResponse { message: string }`.

### GET * (catch-all SPA fallback)
- **Purpose:** Serves the built React SPA (`index.html`) for all non-API routes in production. Only registered in `server/node-build.ts` (the production server entry point), not in the `createServer()` factory used by Netlify functions.
- **Auth:** None
- **Params:** None
- **Response:**
  - For paths starting with `/api/` or `/health` → `404` `{ "error": "API endpoint not found" }`
  - For all other paths → `index.html` (SPA shell for client-side routing)

## Netlify Deployment

The Netlify function at `netlify/functions/api.ts` wraps the entire Express app (via `createServer()`) using `serverless-http`. The `netlify.toml` redirect rule maps `/api/*` → `/.netlify/functions/api/:splat`, so all `/api/*` requests on Netlify are handled by the serverless Express app.

- **Redirect:** `/api/*` → `/.netlify/functions/api/:splat` (status 200, force true)
- **Function bundler:** esbuild
- **External module:** express

## Notes

1. **No authentication on any endpoint.** The Express app uses `cors()` with default options (allows all origins) and has no auth middleware (no JWT, session, API key, or OAuth). All endpoints are publicly accessible.

2. **Minimal API surface.** Only two real API endpoints exist (`/api/ping` and `/api/demo`). Both are scaffolding/demo endpoints with no business logic. The repo is a Builder.io Fusion Starter template that has not yet been extended with real API routes.

3. **Client uses mock data, not API calls.** The React client (`client/pages/Videos.tsx`, `Profile.tsx`, `VideoPreview.tsx`, etc.) uses hardcoded mock data and placeholder URLs (`/api/placeholder/...`). No `fetch()` or `axios` calls are made to the backend API from the client. The `/api/placeholder/` paths are not served by any route — they appear to be leftover placeholders.

4. **Single route file.** `server/routes/` contains only `demo.ts`. No additional route files exist.

5. **Express 5.** The app uses Express 5.1.0, which has some breaking changes from Express 4 (e.g. async error handling, removed methods). Route definitions are compatible.

6. **CORS wide open.** `cors()` is called with no configuration, allowing requests from any origin. This is appropriate for a starter template but should be tightened for production use.

7. **No input validation.** Neither endpoint accepts or validates any input. `zod` is listed as a dependency but is not used in any server route.

8. **No test coverage for API.** The only test file found is `client/lib/utils.spec.ts` (testing the `cn` utility). No API/route tests exist.