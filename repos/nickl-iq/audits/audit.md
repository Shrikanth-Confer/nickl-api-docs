# Nickl.IQ — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/Nickl.IQ
- **Stack:** Express.js (TypeScript) + Vite SPA frontend, MariaDB database, Stripe billing, AWS Bedrock AI agent
- **Auth:** None — no authentication middleware on any endpoint. CORS is wide-open (`cors()` with no config). Stripe secret key is hardcoded in source.
- **Scanned:** 2026-07-07

## Architecture

The app has two server entry points:

1. **`server/index.ts`** — `createServer()` returns an Express app with all API routes registered. Used by `server/node-build.ts` which serves the SPA + API on a single port (default 3000).
2. **`api/index.ts`** — Minimal Vercel serverless entry point. Re-exports `/products` (mapped to `/products` on Vercel) and a root `/` health check. `vercel.json` rewrites all routes to `/api`.

All API endpoints live under the `/api/` prefix (in the standalone server). The Vercel deployment exposes a subset.

---

## Endpoints

### GET /api/ping
- **Purpose:** Health check / connectivity test. Returns a static greeting.
- **Auth:** None
- **Params:** None
- **Response:** `200` — `{ message: string }` (e.g. `{ "message": "Hello from Express server v2!" }`)

---

### GET /api/demo
- **Purpose:** Demo endpoint returning a static message. Used as a scaffold/test route.
- **Auth:** None
- **Params:** None
- **Response:** `200` — `DemoResponse` = `{ message: string }` (e.g. `{ "message": "Hello from Express server" }`)

---

### POST /api/create-subscription
- **Purpose:** Creates a Stripe customer (or retrieves existing by email), creates/retrieves a "SKU Tracking Service" product+price ($20/SKU/year), and creates a subscription with a 6-month free trial. Returns subscription details and payment intent client secret if further action is needed.
- **Auth:** None — endpoint is publicly exposed. Stripe secret key is hardcoded in the source file.
- **Params (JSON body):**
  - `paymentMethodId` (string, required) — Stripe payment method ID
  - `skuCount` (number, required) — Number of SKUs to subscribe for (determines quantity/price)
  - `customerInfo` (object, required):
    - `email` (string, required)
    - `fullName` (string, required)
    - `phoneNumber` (string, optional)
    - `companyName` (string, optional)
    - `location` (string, optional)
    - `ipAddress` (string, optional)
- **Response (success):** `200` —
  ```json
  {
    "subscription": { /* Stripe Subscription object */ },
    "success": true,
    "message": "Subscription created successfully!"
    // OR "clientSecret": "...", "requiresAction": true if 3DS needed
  }
  ```
- **Response (error):** `400` / `500` — `{ error: string, type?: string }`

---

### GET /api/get-subscription
- **Purpose:** Retrieves full billing/subscription data for a customer by email — subscription details, trial status, payment methods, and billing history (recent invoices).
- **Auth:** None — anyone can query any customer's billing data by email.
- **Params (query):**
  - `customerEmail` (string, required) — Customer's email address
- **Response (success):** `200` —
  ```json
  {
    "hasSubscription": true,
    "subscription": {
      "id": "sub_...",
      "plan": "SKU Tracking Service",
      "status": "active",
      "currentPeriodEnd": "YYYY-MM-DD",
      "nextBillingDate": "YYYY-MM-DD",
      "skuCount": number,
      "pricePerSKU": number,
      "totalAmount": number,
      "billingPeriod": "year",
      "createdAt": "ISO date",
      "isInTrial": boolean,
      "trialEnd": "YYYY-MM-DD" | null,
      "trialDaysRemaining": number
    },
    "customer": { "id": "...", "email": "...", "name": "...", "phone": "...", "description": "...", "metadata": {} },
    "paymentMethods": [
      { "id": "pm_...", "type": "card", "brand": "visa", "last4": "4242", "expiryMonth": 12, "expiryYear": 2030, "isDefault": true }
    ],
    "billingHistory": [
      { "id": "in_...", "date": "YYYY-MM-DD", "description": "...", "amount": number, "status": "paid", "downloadUrl": "https://..." }
    ]
  }
  ```
- **Response (not found):** `404` — `{ error: string, hasSubscription: false }`
- **Response (error):** `500` — `{ error: string, hasSubscription: false }`

---

### POST /api/attach-payment-method
- **Purpose:** Attaches a new Stripe payment method to an existing customer (found by email). Supports card and ACH payment methods.
- **Auth:** None
- **Params (JSON body):**
  - `paymentMethodId` (string, required) — Stripe payment method ID to attach
  - `customerEmail` (string, required) — Email of existing Stripe customer
- **Response (success):** `200` —
  ```json
  {
    "success": true,
    "paymentMethodId": "pm_...",
    "customerId": "cus_...",
    "type": "card" | "us_bank_account"
  }
  ```
- **Response (error):** `400` / `404` — `{ error: string }`

---

### POST /api/update-subscription
- **Purpose:** Updates an existing subscription's SKU count. Finds customer by email, locates active subscription, updates quantity with prorated billing (`proration_behavior: "always_invoice"`).
- **Auth:** None
- **Params (JSON body):**
  - `customerEmail` (string, required) — Customer's email
  - `newSKUCount` (number, required) — New SKU quantity (1–1000)
- **Response (success):** `200` —
  ```json
  {
    "success": true,
    "subscription": {
      "id": "sub_...",
      "customerId": "cus_...",
      "oldSKUCount": number,
      "newSKUCount": number,
      "oldAnnualCost": number,
      "newAnnualCost": number,
      "costDifference": number,
      "pricePerSKU": 20,
      "status": "active",
      "currentPeriodEnd": "ISO date"
    }
  }
  ```
- **Response (error):** `400` / `404` / `500` — `{ error: string }`

---

### GET /api/products
- **Purpose:** Queries the MariaDB `products` table for up to 10 product records (id, name, category, brand). Falls back to a DB connectivity ping if the table doesn't exist yet.
- **Auth:** None
- **Params:** None
- **Response (with table):** `200` —
  ```json
  {
    "ok": true,
    "source": "db",
    "count": number,
    "products": [{ "id": ..., "name": ..., "category": ..., "brand": ... }]
  }
  ```
- **Response (no table, DB connected):** `200` —
  ```json
  {
    "ok": true,
    "source": "db",
    "message": "Connected to MariaDB. Create a `products` table to return products.",
    "ping": { "ok": true, "now": "..." }
  }
  ```
- **Response (DB error):** `500` — `{ ok: false, error: string }`

---

### GET / (Vercel entry only)
- **Purpose:** Root health check for the Vercel serverless deployment. Returns plain text "Express on Vercel".
- **Auth:** None
- **Params:** None
- **Response:** `200` — `"Express on Vercel"` (text)

---

### GET /products (Vercel entry only)
- **Purpose:** Same handler as `/api/products` above, exposed at `/products` on the Vercel serverless deployment (no `/api` prefix).
- **Auth:** None
- **Params:** None
- **Response:** Same as GET /api/products

---

### GET * (SPA fallback — not an API)
- **Purpose:** Catch-all route in `node-build.ts` that serves `index.html` for all non-API, non-`/health` routes (SPA routing). Returns 404 JSON for unmatched `/api/*` or `/health` paths.
- **Auth:** N/A (static file serving)

---

## Client-Side Service: AWS Bedrock Agent (Not an HTTP API)

The chatbot component (`client/components/chatbot/Chat.tsx`) communicates with an AWS Bedrock Agent directly from the browser via `client/services/bedrockService.js`. This is **not** a server-side API endpoint — it's a client-side AWS SDK call using credentials from `import.meta.env` (VITE_AWS_*).

- **Service:** `BedrockAgentRuntimeClient.invokeAgent()`
- **Agent Alias:** `7JYVRHWMFR`
- **Input:** `{ agentId, sessionId, inputText }` — prepends current date to user message
- **Output:** `{ text: string, chartData: object|null, presignedUrls: string[] }` — parses `<chart>...</chart>` tags and presigned URLs from response

## Client-Side Service: EmailJS (Not an HTTP API)

The app uses EmailJS (`@emailjs/browser`) for the beta access request form. This is a client-side email service, not a server API endpoint. Configured via `NEXT_PUBLIC_EMAILJS_*` env vars.

## Client-Side: ipapi.co

The startup modal (`startup-modal.tsx`) fetches geolocation data from `https://ipapi.co/json/` (third-party, not a Nickl.IQ endpoint).

---

## Notes

### Security Concerns

1. **No authentication on any endpoint.** There is no JWT, session, API key, or any auth middleware. All endpoints are publicly accessible. The Stripe billing endpoints can be invoked by anyone to create subscriptions, view billing data, attach payment methods, or modify subscriptions for any customer email.

2. **Stripe secret key hardcoded in source.** The test key `sk_test_51Rmfxt...` is embedded directly in `create-subscription.ts`, `get-subscription.ts`, `attach-payment-method.ts`, and `update-subscription.ts`. It should be moved to an environment variable.

3. **CORS wide open.** `app.use(cors())` with no configuration allows any origin to call all API endpoints.

4. **Customer data exposure.** `GET /api/get-subscription?customerEmail=any@email.com` returns full billing details, payment methods (brand, last4, expiry), and invoice history for any email with no auth. This is a data leakage risk.

5. **No rate limiting.** No rate limiting middleware is configured on any endpoint.

6. **SQL injection surface.** The `/api/products` endpoint uses parameterized queries (via `conn.query` with a static string), which is safe. However, the overall DB layer has no query-level protection patterns beyond this one static query.

7. **No input sanitization.** Body/params are not sanitized beyond basic existence checks. `customerInfo` fields are passed directly into Stripe metadata and customer creation.

### Architecture Notes

- The app is based on a "Fusion Starter" template (package name: `fusion-starter`).
- Two deployment modes: standalone Express server (`server/node-build.ts`) and Vercel serverless (`api/index.ts` + `vercel.json`).
- The Vercel deployment only exposes `/` and `/products`; all other endpoints are only available on the standalone server.
- Database: MariaDB via `mariadb` npm package, connection pooled (limit 5). Env vars: `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_SCHEMA`.
- The `api-example/send-notification.js` is a reference snippet for email notifications (nodemailer) — it is NOT wired into any server route. It's documentation only.