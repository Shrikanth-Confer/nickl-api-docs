# AEP-TFG — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/AEP-TFG
- **App Name:** venture-tracker (v0.1.0)
- **Stack:** Express.js 4.x + TypeScript, React 18 (Vite SPA), Prisma ORM, PostgreSQL
- **Server Entry:** `server/app.ts` (primary, port 8090) and `server/index.ts` (alt/serverless factory `createServer()`)
- **Auth:** **No server-side authentication.** All endpoints are publicly accessible. Client-side uses a mock `AuthContext` with hardcoded users in localStorage — no JWT, session, or token sent to the server. CORS is `origin: "*"`.
- **Database:** Prisma + PostgreSQL (`Investor`, `Founder`, `Interaction`, `InvestorFounderMatchCluster`, `InvestorFounderMatch`, `FounderInvestorMatch` tables)
- **Scanned:** 2026-07-07

---

## Endpoints

### Two Server Variants

The repo contains **two Express app definitions**:

1. **`server/app.ts`** — the primary standalone server (port 8090). Mounts `databaseRouter`, `simpleTestRouter`, `checkRatingRouter` under `/api`. Also defines a `/health` route and SPA catch-all.
2. **`server/index.ts`** — a `createServer()` factory (used for serverless/alt deployment). Mounts `databaseRouter` under both `/api` and `/`, plus `testRouter` and `demo`/`progression` routes directly.

Routes from `database.ts` are mounted under `/api` in `app.ts` and under both `/api` and `/` in `index.ts`. Below, each endpoint is documented once with its effective path(s).

---

### Health & Misc

#### GET /health
- **Purpose:** Health check for the primary Express server.
- **Auth:** None
- **Params:** None
- **Response:** `{ status: "healthy", timestamp: ISO string, server: "pure-express", port: 8090 }`
- **Source:** `server/app.ts`

#### GET /api/ping
- **Purpose:** Simple ping endpoint (only in `server/index.ts`).
- **Auth:** None
- **Params:** None
- **Response:** `{ message: string (env PING_MESSAGE or "ping"), timestamp: ISO string }`
- **Source:** `server/index.ts`

#### GET /ping
- **Purpose:** Alternate ping endpoint (only in `server/index.ts`).
- **Auth:** None
- **Params:** None
- **Response:** `{ message: "API server running", timestamp: ISO string }`
- **Source:** `server/index.ts`

#### GET /api/demo
- **Purpose:** Demo endpoint returning a hello message.
- **Auth:** None
- **Params:** None
- **Response:** `{ message: "Hello from Express server" }` (200)
- **Source:** `server/routes/demo.ts` via `server/index.ts`

---

### Investors

#### GET /api/investors
- **Purpose:** List all investors with pagination support.
- **Auth:** None
- **Params (Query):** `page` (int, default 1), `limit` (int, default 50)
- **Response:** Array of investor objects with BigInt fields (`check_min_usd`, `check_max_usd`, `typical_check_usd`) serialized as strings. Ordered by `created_at ASC`.
- **Source:** `server/routes/database.ts`

#### GET /investors *(index.ts only — mounted at root)*
- **Purpose:** Same as above, also accessible at `/investors` (no `/api` prefix) when using `createServer()`.
- **Auth:** None
- **Params:** Same as above
- **Response:** Same as above

#### GET /api/investors/:id
- **Purpose:** Get a single investor by ID, including related interactions (with founder data).
- **Auth:** None
- **Params (Path):** `id` (int)
- **Response:** Investor object with `interactions[]` array (each interaction includes nested `founder` object). BigInt fields serialized as strings. 404 if not found.
- **Source:** `server/routes/database.ts`

#### POST /api/investors
- **Purpose:** Create a new investor record.
- **Auth:** None
- **Params (Body):** Full investor object. Required: `name` (string), `email` (string). Other fields passed through to Prisma `create()`.
- **Response:** 201 with created investor object (BigInt fields as strings). 400 if name/email missing.
- **Source:** `server/routes/database.ts`

#### GET /api/investors-with-matches
- **Purpose:** List investors with their match counts from `InvestorFounderMatchCluster`.
- **Auth:** None
- **Params (Query):** `page` (int, default 1), `limit` (int, default 50)
- **Response:** Array of investor objects with additional `match_count` (int) field. BigInt fields as strings.
- **Source:** `server/routes/database.ts`

---

### Founders

#### GET /api/founders
- **Purpose:** List all founders (companies) with pagination support.
- **Auth:** None
- **Params (Query):** `page` (int, default 1), `limit` (int, default 50)
- **Response:** Array of founder objects with many BigInt fields serialized as strings (`requested_check_usd`, `total_raised_usd`, `avg_contract_usd`, `presales_usd`, `founder_salary_usd`, `burn_estimate_usd`, `mvp_cost_usd`, `infra_cost_usd`, `legal_cost_usd`, `tam_usd`, `sam_usd`, `som_usd`). Ordered by `created_at ASC`.
- **Source:** `server/routes/database.ts`

#### GET /founders *(index.ts only — mounted at root)*
- **Purpose:** Same as above, accessible without `/api` prefix via `createServer()`.
- **Auth:** None
- **Params:** Same
- **Response:** Same

---

### Interactions

#### GET /api/interactions
- **Purpose:** List recent investor-founder interactions, including nested investor and founder data.
- **Auth:** None
- **Params:** None
- **Response:** Array of interaction objects (max 50, ordered by `created_at DESC`), each with `investor` and `founder` nested objects.
- **Source:** `server/routes/database.ts`

---

### Investor-Founder Matches

#### GET /api/investor-matches/:investorId
- **Purpose:** Get company matches for a specific investor from the `InvestorFounderMatchCluster` table.
- **Auth:** None
- **Params (Path):** `investorId` (int)
- **Response:** Array of transformed match objects: `{ id, name, slug, category, stage, investmentStage, description, fundingAmount, rank, sectors[], revenue, arr, mrr, userCount, hasContracts, hasRevenue, benRating, investorRating }`. Match scores/percentages have been removed. Returns `[]` if table doesn't exist. 400 if invalid ID.
- **Source:** `server/routes/database.ts`

---

### Connection / Test

#### GET /api/test/connection
- **Purpose:** Test database connection pool health.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, message: "Connection pool working", data: { foundersCount, investorsCount, connectionPool: "200", timeout: "120s", port: "8081" } }`
- **Source:** `server/routes/database.ts`

#### GET /api/simple-test
- **Purpose:** Simple database test — creates a fresh PrismaClient, counts founders/investors, disconnects.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, data: { foundersCount, investorsCount, message: "Simple test successful" } }`
- **Source:** `server/routes/simple-test.ts`

#### GET /api/test/db *(index.ts only)*
- **Purpose:** Full database connection test with verbose logging. Imports PrismaClient, connects, counts, disconnects.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, message: "Database connection successful", data: { foundersCount, investorsCount, databaseUrl: "configured"|"missing" } }` or `{ success: false, error, stack }`
- **Source:** `server/routes/test.ts` via `server/index.ts`

---

### Progression Tracking

#### GET /api/progression
- **Purpose:** Get all companies' progression data (in-memory storage, not database-backed).
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, data: CompanyProgression[], count: number }` where each item includes `completionPercentage`.
- **Source:** `server/routes/progression.ts` via `server/index.ts`

#### GET /api/progression/:companyId
- **Purpose:** Get progression tracking for a specific company.
- **Auth:** None
- **Params (Path):** `companyId` (string)
- **Response:** `{ success: true, data: { ...progression, completionPercentage, stepLabels } }` or 404 `{ success: false, error: "Company progression not found" }`
- **Source:** `server/routes/progression.ts` via `server/index.ts`

#### POST /api/progression/:companyId
- **Purpose:** Initialize progression tracking for a new company.
- **Auth:** None
- **Params (Path):** `companyId` (string)
- **Params (Body):** `{ companyName?: string, initialSteps?: Partial<CompletionCriteria>, updatedBy?: string }`
- **Response:** 201 `{ success: true, data: { ...progression, completionPercentage }, message }` or 409 if already exists.
- **Source:** `server/routes/progression.ts` via `server/index.ts`

#### PUT /api/progression/:companyId
- **Purpose:** Update multiple progression steps at once for a company.
- **Auth:** None
- **Params (Path):** `companyId` (string)
- **Params (Body):** `{ steps: Partial<CompletionCriteria>, updatedBy?: string }`
- **Response:** `{ success: true, data: { companyId, companyName, updatedSteps[], completionCriteria, achievementDates, completionPercentage, lastUpdated, updatedBy }, message }`
- **Source:** `server/routes/progression.ts` via `server/index.ts`

#### PUT /api/progression/:companyId/:step
- **Purpose:** Update a single progression step for a company.
- **Auth:** None
- **Params (Path):** `companyId` (string), `step` (one of: `welcomeSurvey`, `deckSubmission`, `pitchAnalysis`, `roastMyPitchDeck`, `dugoutSubmission`, `bullPenSubmission`, `lineUp`, `benFilter`)
- **Params (Body):** `{ completed: boolean, updatedBy?: string }`
- **Response:** `{ success: true, data: { companyId, companyName, step, stepLabel, completed, previousState, completionPercentage, achievementDate, lastUpdated, updatedBy }, message }`
- **Source:** `server/routes/progression.ts` via `server/index.ts`

---

### Ben Rating — Check & Update

#### GET /api/check-ben-rating/:investorId/:founderId
- **Purpose:** Check the `ben_rating` value for a specific investor-founder match in `InvestorFounderMatchCluster`.
- **Auth:** None
- **Params (Path):** `investorId` (int), `founderId` (int)
- **Response:** `{ investorId, founderId, matchFound: boolean, match: object|null, benRating: number|null }`
- **Source:** `server/routes/database.ts`

#### GET /api/check-ben-rating/:investorName/:companyName
- **Purpose:** Check ben_rating by investor name and company name (from `check-rating.ts` router).
- **Auth:** None
- **Params (Path):** `investorName` (string), `companyName` (string)
- **Response:** `{ found: boolean, matches?: array, message?: string, alternativeMatches?: array }`
- **Source:** `server/routes/check-rating.ts`

#### GET /api/check-tim-roger-rating
- **Purpose:** Hardcoded check for Tim Putnam (investor 976) → Roger (founder 93) ben_rating.
- **Auth:** None
- **Params:** None
- **Response:** `{ message: string, matchFound: boolean, match: object|null, benRating: number|null }`
- **Source:** `server/routes/database.ts`

#### POST /api/update-ben-rating
- **Purpose:** Update the `ben_rating` for a specific investor-founder match in `InvestorFounderMatchCluster`.
- **Auth:** None
- **Params (Body):** `{ investorId: int, founderId: int, benRating: int|null }`
- **Response:** `{ success: true, message: string, updatedRecords: int, investorId, founderId, benRating }`
- **Source:** `server/routes/database.ts`

#### GET /api/lookup-ben-rating/:investorName/:companyName
- **Purpose:** Look up ben_rating by investor name and company name. Falls back to listing available companies under the investor.
- **Auth:** None
- **Params (Path):** `investorName` (string), `companyName` (string)
- **Response:** `{ found: true, matches: array, benRating: number }` or `{ found: false, message: string, availableCompanies: array }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Investor/Founder Search

#### GET /api/debug/investor/:name
- **Purpose:** Search for investors by name or company (case-insensitive, contains match).
- **Auth:** None
- **Params (Path):** `name` (string)
- **Response:** `{ searchTerm, found: int, investors: [{ id, name, company, email }] }` (max 10)
- **Source:** `server/routes/database.ts`

#### GET /api/debug/company/:name
- **Purpose:** Search for founders/companies by name or company (case-insensitive, contains match).
- **Auth:** None
- **Params (Path):** `name` (string)
- **Response:** `{ searchTerm, found: int, companies: [{ id, name, company, email }] }` (max 10)
- **Source:** `server/routes/database.ts`

#### GET /api/debug/match/:investorId/:founderId
- **Purpose:** Check all match tables (`InvestorFounderMatchCluster`, `InvestorFounderMatch`, `FounderInvestorMatch`) for a specific investor-founder pair.
- **Auth:** None
- **Params (Path):** `investorId` (int), `founderId` (int)
- **Response:** `{ investorId, founderId, clusterMatch: object|null, ifMatch: object|null, fiMatch: object|null }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Database Inspection

#### GET /api/debug/tables
- **Purpose:** Test access to all match tables and report counts.
- **Auth:** None
- **Params:** None
- **Response:** `{ investorCount, founderCount, clusterCount, ifCount, fiCount, tablesAccessible: { investors, founders, clusterMatches, ifMatches, fiMatches } }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/all-tables
- **Purpose:** List all tables in the public schema.
- **Auth:** None
- **Params:** None
- **Response:** `{ tables: [{ table_name }], count: int }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/raw-tables
- **Purpose:** List all tables with "match" in their name.
- **Auth:** None
- **Params:** None
- **Response:** `{ matchTables: [{ table_name }], message: string }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/count-ids
- **Purpose:** Count records in `Investor`, `Founder`, and `InvestorFounderMatchCluster` tables.
- **Auth:** None
- **Params:** None
- **Response:** `{ investorIdCount: int, founderIdCount: int, matchIdCount: int }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/count-investorfounder-ids
- **Purpose:** Count records in `InvestorFounderMatch` table.
- **Auth:** None
- **Params:** None
- **Response:** `{ investorFounderMatchIdCount: int }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Interactions

#### GET /api/debug/interaction/:investorId/:founderId
- **Purpose:** Check interactions between a specific investor and founder, including name-based fuzzy matches.
- **Auth:** None
- **Params (Path):** `investorId` (int), `founderId` (int)
- **Response:** `{ directMatch: object|null, nameMatches: [{ id, investorName, founderCompany, status, verdict }] }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Match Creation/Manipulation

#### POST /api/debug/create-match
- **Purpose:** Create a match between Mike Dowdle (investor 153) and Roger (founder 93). Hardcoded IDs.
- **Auth:** None
- **Params (Body):** None (hardcoded)
- **Response:** `{ success: true, matchId, message, details: { investorName, investorCompany, founderName, founderCompany, totalScore, benRating } }`
- **Source:** `server/routes/database.ts`

#### POST /api/debug/raw-create-match
- **Purpose:** Create `InvestorFounderMatchCluster` table if not exists, then insert Mike Dowdle → Roger match using raw SQL.
- **Auth:** None
- **Params (Body):** None (hardcoded)
- **Response:** `{ success: true, message, match: object|null }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/setup-match
- **Purpose:** Full setup: create table, add unique constraint, insert Mike Dowdle → Roger match, verify.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, message, matchCount, matches: array }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/insert-match
- **Purpose:** Simple insert of Mike Dowdle → Roger match via raw SQL.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, insertResult, matches: array }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/create-chad-roger-match
- **Purpose:** Create a match between Chad Brown (investor 666) and Roger (founder 93). Hardcoded.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, message, insertResult, matches: array }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/clean-artificial-matches
- **Purpose:** Delete manually created matches (investor 153→93, 666→93) and check remaining state.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, deletedCount, message, remainingMatches, rogerRealMatches, rogerMatches: array }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Ben Rating Inspection

#### GET /api/debug/founder-matches/:founderId
- **Purpose:** Get all investor matches for a specific founder with details.
- **Auth:** None
- **Params (Path):** `founderId` (int)
- **Response:** `{ founderId, totalMatches: int, matches: [{ investorId, investorName, investorCompany, matchScore, benRating, sectors }] }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/founder-93-matches
- **Purpose:** Count matches for founder ID 93 in `InvestorFounderMatch` table.
- **Auth:** None
- **Params:** None
- **Response:** `{ founderId: 93, matchCount: int }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/founder-93-investor-companies
- **Purpose:** Get investor companies matched with founder 93, grouped by count.
- **Auth:** None
- **Params:** None
- **Response:** `{ founderId: 93, totalInvestorCompanies: int, investorCompanies: [{ investor_company, count }] }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/check-ben-rating
- **Purpose:** Check if `ben_rating` column exists in `InvestorFounderMatch` table and list its values.
- **Auth:** None
- **Params:** None
- **Response:** `{ tableColumns: [{ column_name, data_type }], benRatingExists: boolean, benRatingValues: [{ ben_rating, count }] }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/ben-rating-simple
- **Purpose:** Quick check: try selecting `ben_rating` from first 5 rows of `InvestorFounderMatch`.
- **Auth:** None
- **Params:** None
- **Response:** `{ sample: array, hasBenRating: boolean }` or `{ error: string, hasBenRating: false }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/test-write-ben-rating
- **Purpose:** Test writing `ben_rating = 3` to row ID 1 in `InvestorFounderMatch`, then read back.
- **Auth:** None
- **Params:** None
- **Response:** `{ success: true, updateResult, updatedRecord, canWrite: boolean }` or `{ success: false, error, canWrite: false }`
- **Source:** `server/routes/database.ts`

#### GET /api/debug/raw-match/:investorId/:founderId
- **Purpose:** Check raw match existence in `InvestorFounderMatchCluster` by IDs.
- **Auth:** None
- **Params (Path):** `investorId` (int), `founderId` (int)
- **Response:** `{ investorId, founderId, matchExists: boolean, matches: array }`
- **Source:** `server/routes/database.ts`

---

### Debug Endpoints — Company Lookup

#### GET /api/company-by-slug/:slug
- **Purpose:** Look up a company (Founder record) by a URL slug — matches against normalized company name.
- **Auth:** None
- **Params (Path):** `slug` (string)
- **Response:** `{ found: true, company: FounderRow }` or `{ found: false, message: string }`
- **Source:** `server/routes/database.ts`

#### GET /api/test-company-slug/:slug
- **Purpose:** Test slug generation for companies containing a search term. Shows how company names map to slugs.
- **Auth:** None
- **Params (Path):** `slug` (string)
- **Response:** `{ searchSlug, found: boolean, matchingCompany?: object, allSlugs: [{ id, company, founder, generatedSlug, matches }] }` (max 10)
- **Source:** `server/routes/database.ts`

#### GET /api/search-investors-by-company/:companyName
- **Purpose:** Find all investors matched with a specific company name.
- **Auth:** None
- **Params (Path):** `companyName` (string)
- **Response:** `{ companyName, matchedInvestors: array, totalMatches: int }`
- **Source:** `server/routes/database.ts`

#### GET /api/compare-ids/:companyName
- **Purpose:** Compare a company's ID across `Founder` table and `InvestorFounderMatchCluster` table.
- **Auth:** None
- **Params (Path):** `companyName` (string)
- **Response:** `{ companyName, founderTable: { found, record }, matchClusterTable: { found, records, uniqueFounderIds }, idsMatch: boolean }`
- **Source:** `server/routes/database.ts`

#### GET /api/lookup-startup/:companyName
- **Purpose:** Look up startup records from the `Founder` table by company or founder name.
- **Auth:** None
- **Params (Path):** `companyName` (string)
- **Response:** `{ found: true, records: array, summary: { id, name, company, email, website, productStage, requestedCheck, totalRaised, category, description, createdAt } }` or `{ found: false, message: string }`
- **Source:** `server/routes/database.ts`

---

### SPA Catch-All

#### GET * (catch-all)
- **Purpose:** Serve the React SPA `index.html` for any non-API route. Returns 404 JSON for unmatched `/api/*` paths.
- **Auth:** None
- **Params:** None
- **Response:** HTML file for SPA routes; 404 JSON `{ error: "API route not found", path, availableRoutes: [...] }` for unmatched API paths.
- **Source:** `server/app.ts`

#### ALL * (catch-all in index.ts)
- **Purpose:** Debug catch-all for the `createServer()` variant. Logs unmatched routes and returns available routes.
- **Auth:** None
- **Response:** 404 `{ error: "Route not found", path, method, availableRoutes: ["/ping", "/api/ping", "/investors", "/founders", "/api/investors", "/api/founders"] }`
- **Source:** `server/index.ts`

---

## Notes

### Critical Security Findings

1. **No Authentication on ANY endpoint.** The server has no JWT, session, OAuth, or API key middleware. All routes are publicly accessible. The `AuthContext` in the client is entirely mock/localStorage-based and never sends auth state to the server.

2. **CORS wide open.** `cors({ origin: "*", credentials: true })` — allows any origin to call all endpoints.

3. **No input sanitization.** POST `/api/investors` passes `req.body` directly to Prisma `create()` without field validation or whitelisting — potential for mass assignment / injection of unexpected fields.

4. **Debug endpoints exposed in production.** ~20+ debug endpoints (data manipulation, table creation, match insertion/deletion, raw SQL execution) are mounted alongside production routes with no access control. These include:
   - `POST /api/debug/create-match` — creates matches with hardcoded IDs
   - `GET /api/debug/setup-match` — creates tables and inserts data via GET
   - `GET /api/debug/clean-artificial-matches` — deletes data via GET
   - `GET /api/debug/test-write-ben-rating` — writes to DB via GET
   - `POST /api/debug/raw-create-match` — executes raw SQL (CREATE TABLE + INSERT)

5. **GET requests with side effects.** Multiple GET endpoints perform INSERT/UPDATE/DELETE/CREATE TABLE operations — violates REST semantics and is susceptible to CSRF and accidental triggering.

6. **Hardcoded credentials in client code.** `AuthContext.tsx` contains plaintext passwords for 4 mock users (e.g., `admin123`, `kevin123`).

### Architecture Notes

- **Two server entry points** exist (`app.ts` and `index.ts`) with overlapping but different route mounts. `app.ts` is the primary standalone server (port 8090). `index.ts` exports a `createServer()` factory for serverless/alternative deployment.
- **Progression tracking uses in-memory `Map`** — data is lost on server restart. Not database-backed.
- **BigInt serialization** is handled globally via `BigInt.prototype.toJSON` in `app.ts` and manually in route handlers.
- **Prisma client** is managed via `getSinglePrismaInstance()` in `server/lib/prisma.ts` for connection pooling.
- **No rate limiting** on any endpoint.
- **No request validation middleware** (e.g., no Joi, Zod, or express-validator).

### Endpoint Count Summary

| Category | Count |
|----------|-------|
| Health/Ping | 4 |
| Investors (CRUD) | 4 |
| Founders (read) | 2 |
| Interactions | 2 |
| Investor-Founder Matches | 1 |
| Connection/Test | 3 |
| Progression Tracking | 5 |
| Ben Rating Check/Update | 5 |
| Debug — Search | 3 |
| Debug — DB Inspection | 4 |
| Debug — Match Manipulation | 6 |
| Debug — Ben Rating Inspection | 7 |
| Debug — Company Lookup | 5 |
| Catch-All | 2 |
| **Total** | **~49** |