# AEPTFGV2 — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/AEPTFGV2
- **Stack:** Express.js (TypeScript) + React (Vite SPA), Prisma ORM, PostgreSQL, Netlify serverless deployment
- **Auth:** Optional `X-API-Key` header (env var `API_KEY` / `VITE_API_KEY`). No JWT, no session, no OAuth. Most endpoints have **no authentication** — the API key is only used for the external AI analysis service proxy calls and client-side health pings.
- **Database:** PostgreSQL via Prisma (`DATABASE_URL` env var)
- **Deployment:** Netlify Functions (serverless-http wrapping the Express app). All `/api/*` routes are redirected to `/.netlify/functions/api/:splat` via `netlify.toml`.
- **Scanned:** 2026-07-07

## Endpoints

### GET /api/ping
- **Purpose:** Simple ping/health check. Returns the configured `PING_MESSAGE` env var (default: `"ping"`).
- **Auth:** None
- **Params:** None
- **Response:** `{ message: string }`

---

### GET /api/health
- **Purpose:** Health check that tests database connectivity by running `SELECT 1`.
- **Auth:** None
- **Params:** None
- **Response (200):** `{ status: "healthy", database: "connected", timestamp: string }`
- **Response (500):** `{ status: "unhealthy", database: "disconnected", error: string, timestamp: string }`

---

### GET /api/demo
- **Purpose:** Demo/test endpoint returning a static greeting message.
- **Auth:** None
- **Params:** None
- **Response:** `{ message: "Hello from Express server" }`

---

### GET /api/founders
- **Purpose:** Fetch all founders (up to 1000), ordered by `updated_at` desc. Includes investor match count per founder.
- **Auth:** None
- **Params:** None
- **Response:** `{ data: Founder[], total: number, success: boolean }` where Founder includes id, company, name, email, website, discord_username, product_stage, funding_stage, requested_check_usd (string), summary_text, revenue_usd, arr_usd, mrr_usd, sectors, regions, industry, vertical, city, state, temperature, verdict, engagement_tier, founder_type, paying_customers, user_count, gdrive_file_id, created_at, updated_at, investors_matched (number)

---

### POST /api/founders
- **Purpose:** Create a new founder record. Validates required fields (company, name, email). Checks for duplicate email and company name.
- **Auth:** None
- **Params (body):**
  - `company` (string, required), `name` (string, required), `email` (string, required)
  - Optional: `website`, `phone`, `linked_in`, `discord_username`, `founded_year`, `industry`, `vertical`, `product_stage`, `funding_stage`, `elevator_pitch`, `summary_text`, `business_models` (array), `sectors` (array), `regions` (array), `requested_check_usd` (string/number), `total_raised_usd` (string/number), `revenue_usd` (string/number), `arr_usd` (string/number), `mrr_usd` (string/number), `user_count` (number), `paying_customers` (number)
- **Response (200):** `{ data: Founder, success: boolean }`
- **Response (400):** `{ error: string, success: false }` — missing required fields or duplicate email/company
- **Response (500):** `{ error: string, success: false, details: string }`

---

### GET /api/founders/:id
- **Purpose:** Fetch a single founder by ID, including their investor match cluster data (with investor details).
- **Auth:** None
- **Params (path):** `id` (integer, founder ID)
- **Response (200):** `{ data: FounderWithMatches, success: boolean }` — includes full founder record with `investorFounderMatchesCluster` array (investor id, name, company, investor_type, typical_check_usd, preferred_sectors, preferred_stages)
- **Response (404):** `{ error: "Founder not found", success: false }`

---

### PUT /api/founders/:founderId
- **Purpose:** Update an existing founder record. Supports partial updates — only provided fields are updated.
- **Auth:** None
- **Params (path):** `founderId` (integer)
- **Params (body):** Any subset of founder fields — company, name, email, website, phone, linked_in, discord_username, industry, vertical, summary_text, gdrive_file_id, product_stage, funding_stage, temperature, engagement_tier, business_models (array), sectors (array), regions (array), requested_check_usd, total_raised_usd, revenue_usd, arr_usd, mrr_usd, user_count, paying_customers
- **Response (200):** `{ data: Founder, success: boolean }`
- **Response (400):** `{ error: "Invalid founder ID", success: false }`
- **Response (404):** `{ error: "Founder not found", success: false }`

---

### GET /api/founders/:id/matches
- **Purpose:** Fetch investor matches for a specific founder, ordered by `total_score` desc (top 50).
- **Auth:** None
- **Params (path):** `id` (integer, founder ID)
- **Response (200):** `{ data: Match[], success: boolean }` — each match includes investor details (id, name, company, investor_type, preferred_sectors, preferred_stages, typical_check_usd, city, state) and match scoring fields (ben_rating, ben_notes, investor_rating, total_score, rank_in_cluster)
- **Response (500):** `{ error: string, success: false }`

---

### POST /api/founder/auth
- **Purpose:** Authenticate a founder by email (case-insensitive). Returns full founder profile if found. This is a **passwordless** auth — only email is required, no password verification.
- **Auth:** None (this IS the auth endpoint, but it's just email lookup)
- **Params (body):** `{ email: string }` (required)
- **Response (200):** `{ data: Founder, success: boolean, message: string }`
- **Response (400):** `{ error: "Email is required", success: false }`
- **Response (404):** `{ error: "No founder found with this email address...", success: false }`

---

### GET /api/investors
- **Purpose:** Fetch all unique investors from the `InvestorFounderMatchCluster` table (grouped by investor), with founder match counts. Ordered by match count desc.
- **Auth:** None
- **Params:** None
- **Response (200):** `{ data: InvestorSummary[], total: number, success: boolean }` — each investor includes id, name, company, preferred_sectors, industries, verticals, fund_stage, preferred_stages, typical_check_usd (string), check_min_usd (string), check_max_usd (string), preferred_regions, city, state, founder_matches (count)

---

### GET /api/investors/:id/matches
- **Purpose:** Fetch founder matches for a specific investor, ordered by `rank_in_cluster` asc (top 50).
- **Auth:** None
- **Params (path):** `id` (integer, investor ID)
- **Response (200):** `{ data: Match[], success: boolean }` — each match includes founder details (id, company, name, discord_username, funding_stage, revenue_usd, industry, sectors, gdrive_file_id) and match scoring fields
- **Response (500):** `{ error: string, success: false }`

---

### GET /api/investors-database
- **Purpose:** Fetch all investors from the `Investor` table (full database), ordered by `created_at` desc. Has a 15-second timeout fallback that returns empty data on failure.
- **Auth:** None
- **Params:** None
- **Response (200):** `{ data: Investor[], total: number, success: boolean }` — full investor records with BigInt fields stringified (check_min_usd, check_max_usd, typical_check_usd)
- **Response (degraded):** `{ data: [], total: 0, success: true, message: "No investors available at this time" }`

---

### POST /api/investors-database
- **Purpose:** Create a new investor record. Validates required fields (name, email). Checks for duplicate email.
- **Auth:** None
- **Params (body):**
  - `name` (string, required), `email` (string, required)
  - Optional: `company`, `website`, `city`, `state`, `linked_in`, `phone`, `investor_type`, `fund_stage`, `check_min_usd`, `check_max_usd`, `typical_check_usd`, `preferred_stages` (array), `preferred_sectors` (array), `preferred_regions` (array), `industries` (array), `verticals` (array), `thesis_text`, `temperature` (default: "COLD")
- **Response (200):** `{ data: Investor, success: boolean }`
- **Response (400):** `{ error: string, success: false }` — missing required fields or duplicate email
- **Response (500):** `{ error: string, success: false, details: string }`

---

### GET /api/investors-database/:investorId
- **Purpose:** Fetch a single investor by ID from the `Investor` table.
- **Auth:** None
- **Params (path):** `investorId` (integer)
- **Response (200):** `{ data: Investor, success: boolean }`
- **Response (400):** `{ error: "Invalid investor ID", success: false }`
- **Response (404):** `{ error: "Investor not found", success: false }`

---

### PUT /api/investors-database/:investorId
- **Purpose:** Update an existing investor record. Supports partial updates.
- **Auth:** None
- **Params (path):** `investorId` (integer)
- **Params (body):** Any subset of investor fields — name, company, email, website, phone, linked_in, city, state, thesis_text, investor_type, fund_stage, temperature, preferred_stages, preferred_sectors, preferred_regions, industries, verticals, portfolio_companies, check_min_usd, check_max_usd, typical_check_usd, years_experience, past_investment_count, exit_count
- **Response (200):** `{ data: Investor, success: boolean }`
- **Response (400):** `{ error: "Invalid investor ID", success: false }`
- **Response (404):** `{ error: "Investor not found", success: false }`

---

### PUT /api/investors-database/:investorId/temperature
- **Purpose:** Update an investor's temperature (engagement heat level).
- **Auth:** None
- **Params (path):** `investorId` (integer)
- **Params (body):** `{ temperature: string }` — must be one of: `COLD`, `NEUTRAL`, `WARM`, `HOT`, `FIRE`
- **Response (200):** `{ data: { id: number, temperature: string }, success: boolean }`
- **Response (400):** `{ error: string, success: false }` — invalid temperature value
- **Response (500):** `{ error: string, success: false, details: string }`

---

### GET /api/stats
- **Purpose:** Fetch dashboard statistics — counts of founders and investor-founder matches (from cluster table).
- **Auth:** None
- **Params:** None
- **Response (200):** `{ data: { founders: number, matches: number }, success: boolean }`

---

### PUT /api/matches/:matchId/rating
- **Purpose:** Update the Ben rating and/or notes for a specific investor-founder match (in `InvestorFounderMatchCluster`).
- **Auth:** None
- **Params (path):** `matchId` (integer)
- **Params (body):** `{ ben_rating?: number (0-3), ben_notes?: string }` — at least one must be provided
- **Response (200):** `{ data: { ...match, ben_rating, ben_notes }, success: boolean }`
- **Response (400):** `{ error: string, success: false }` — invalid rating or no fields provided
- **Response (500):** `{ error: string, success: false, details: string }`

---

### PUT /api/founders/:founderId/ask
- **Purpose:** Update a founder's requested check (ask) amount.
- **Auth:** None
- **Params (path):** `founderId` (integer)
- **Params (body):** `{ requested_check_usd: number | null }` — must be a non-negative number or null
- **Response (200):** `{ data: { id: number, requested_check_usd: string | null }, success: boolean }`
- **Response (400):** `{ error: string, success: false }` — invalid ID or amount
- **Response (404):** `{ error: "Founder not found", success: false }`

---

### GET /api/youtube-videos
- **Purpose:** Fetch the 8 most recent YouTube videos from a hardcoded channel ID (`UCBu-onLPw-IRqZLkdjaYn9g`) via the YouTube RSS feed.
- **Auth:** None
- **Params:** None
- **Response (200):** `{ data: Video[], success: boolean }` — each video has id, videoId, title, description (truncated to 150 chars), thumbnail URL, published date, watch URL
- **Response (500):** `{ error: string, success: false }`

---

### GET /api/deck-analysis/:gdriveFileId
- **Purpose:** Download a pitch deck from Google Drive by file ID and send it to an external AI analysis service. Returns the AI analysis result.
- **Auth:** Optional `X-API-Key` header (passed through to external AI service via `API_KEY` / `VITE_API_KEY` env var)
- **Params (path):** `gdriveFileId` (string, Google Drive file ID)
- **Response (200):** `{ data: AnalysisResult, success: boolean }`
- **Response (400):** `{ error: "Google Drive file ID is required", success: false }`
- **Response (404):** `{ error: "Could not download pitch deck from Google Drive...", success: false }`
- **Response (500):** `{ error: string, success: false }` — includes case when `AI_ANALYSIS_URL` env var is not set

---

### POST /api/ai/deck/analyze
- **Purpose:** Upload a pitch deck file (PDF, PPT, PPTX, DOC, DOCX) for AI analysis. File is sent to an external AI analysis service. Uses multer for file upload handling (10MB limit).
- **Auth:** Optional `X-API-Key` header (passed through to external AI service)
- **Params (body):** Multipart form data with `file` field (max 10MB, accepted types: PDF, PPT, PPTX, DOC, DOCX)
- **Response (200):** `{ evaluation: AnalysisResult, identifiers: { gdrive_file_id: string }, success: boolean }`
- **Response (400):** `{ error: "No file uploaded" | "Invalid file type", success: false }`
- **Response (500):** `{ error: string, success: false }` — includes case when `AI_ANALYSIS_URL` env var is not set

---

### GET /api/credits-config
- **Purpose:** Fetch the credits configuration (earning/cost activity definitions). Stored in a JSON file at `server/data/credits-config.json` with defaults populated on first access.
- **Auth:** None
- **Params:** None
- **Response (200):** `CreditsConfigData` — `{ activities: CreditConfig[], lastUpdated: string }` where each CreditConfig has activity, displayName, baseValue, description, type ("earning" | "cost")

---

### PUT /api/credits-config
- **Purpose:** Update the entire credits configuration (all activities at once).
- **Auth:** None
- **Params (body):** `{ activities: CreditConfig[] }` — each activity must have activity (string), displayName (string), baseValue (non-negative number)
- **Response (200):** `{ success: boolean, config: CreditsConfigData }`
- **Response (400):** `{ error: string }` — invalid activities format

---

### PUT /api/credits-config/:activity
- **Purpose:** Update the credit value for a single activity by activity name.
- **Auth:** None
- **Params (path):** `activity` (string, activity identifier)
- **Params (body):** `{ baseValue: number }` — must be non-negative
- **Response (200):** `{ success: boolean, activity: CreditConfig }`
- **Response (400):** `{ error: string }` — invalid baseValue
- **Response (404):** `{ error: "Activity not found" }`

---

## Netlify Deployment Routing

The `netlify.toml` configures two redirects:
1. `/api/*` → `/.netlify/functions/api/:splat` (force, status 200) — routes all API calls through the serverless function
2. `/*` → `/index.html` (status 200) — SPA fallback for client-side routing

The Netlify function at `netlify/functions/api.ts` wraps the entire Express `createServer()` via `serverless-http`, so all endpoints listed above are accessible under the `/api/` prefix on Netlify.

## Notes

### Security Concerns
1. **No authentication on any endpoint.** There is no JWT, session, OAuth, or API key validation on any Express route. The `X-API-Key` header is only forwarded to an external AI service — it is never validated by the Express app itself. All CRUD operations (create/update founder, create/update investor, update match ratings, update credits config) are completely open.
2. **Passwordless founder auth.** `POST /api/founder/auth` only checks if an email exists in the database — no password, no token, no OTP. Anyone knowing a founder's email can access their full profile.
3. **CORS is wide open.** `app.use(cors())` with no options allows any origin.
4. **No rate limiting** on any endpoint, including the AI deck analysis which proxies to an external paid service.
5. **No input sanitization** beyond basic field validation. SQL injection is mitigated by Prisma's parameterized queries, but there's no XSS protection on stored fields.

### Dead Code
- `server/routes/interactions.ts` exports `getInteractions` and `getStats` handlers but these are **never imported or wired up** in `server/index.ts`. These endpoints are not reachable. The `getStats` in `interactions.ts` also conflicts with the `getStats` in `founders.ts` (which IS wired up and returns founders + matches counts, not the broader founders + investors + interactions counts).

### Data Serialization
- All BigInt fields (requested_check_usd, total_raised_usd, check_min_usd, check_max_usd, typical_check_usd, etc.) are manually converted to strings before JSON serialization. This is consistent across all endpoints that return BigInt data.

### External Service Dependencies
- `AI_ANALYSIS_URL` env var must be set for deck analysis endpoints (`GET /api/deck-analysis/:gdriveFileId` and `POST /api/ai/deck/analyze`). Without it, both return 500 errors.
- `DATABASE_URL` env var is required for Prisma. Without it, the health check will report unhealthy and all data endpoints will fail.
- Google Drive is used as a file source for deck analysis (`GET /api/deck-analysis/:gdriveFileId`).
- YouTube RSS feed is fetched server-side for `GET /api/youtube-videos` (hardcoded channel ID, no API key needed).

### File-Based Storage
- Credits configuration uses a JSON file at `server/data/credits-config.json` rather than the database. This will not persist across Netlify serverless function cold starts (ephemeral filesystem). This is a design flaw for serverless deployment.