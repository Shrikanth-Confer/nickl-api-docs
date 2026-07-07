# Independent Review — nickl-api-docs Repo

**Reviewer:** Orion ⭐  
**Date:** 2026-07-07  
**Branch:** orion/docs  
**Scope:** Full independent cross-check of all 20 repo audits against source code at `/root/clawd-prometheus/nickl-analysis/`

---

## Overall Quality Score: 8/10

The audit suite is thorough, well-structured, and largely accurate. The 4 priority repos (pyromart, AEPTFGV2, AEP-TFG, Nickl.IQ) received deep cross-checking against source code — all security findings are confirmed real and dangerous. The main deductions are for:

- 2 entirely missed API entities in pyromart (Options, Exceptions)
- 1 missed dead code file in AEPTFGV2 (investors.ts)
- 1 dead-code endpoint incorrectly listed as live in AEP-TFG (test/db)
- 3 missed hardcoded credentials in AEP-TFG (aep123, viewer123, demo123)
- Entity count arithmetic errors in pyromart summary table
- Minor count discrepancy in CustomerApp (28 claimed vs 27 in source)

The other 16 repo audits are accurate for what they document — mostly consumer-only apps, scaffolds, and infrastructure configs with no API surface.

---

## Per-Repo Findings

### 1. pyromart — Score: 8.5/10 ✅ Mostly Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/pyromart/`  
**Stack:** PHP / CS-Cart Multi-Vendor v4.12.2.SP1

#### What's Correct
- All 4 API surfaces documented (Core REST, Smart App, SRA, GraphQL) — architecture is accurately described
- All security findings **CONFIRMED**:
  - ✅ Admin backdoor: `admin.php` lines 26-29 — `let_me_2332jsd` param auto-logs in as any `user_id` (defaults to 1 if omitted). **Critical.**
  - ✅ Clover API credentials hardcoded in `config.php` lines 171-172: `CLOVER_AUTH_TOKEN = "Bearer aac85d…3bd2"`, `CLOVER_MERCHANT_ID = "7THBH4R4MYHG1"`
  - ✅ `info.php` (115 bytes, phpinfo), `adminer.php` (387KB, DB admin tool), `smtp.php` (257 bytes), `email.php` (366 bytes), `img1.php` (556 bytes) — all present in web root
  - ✅ `mastermind.php`, `vendor.php` — confirmed present
  - ✅ Diagnostic/test files: `ashoktest.txt`, `asdasd.html`, `test.txt`, `store_closed.html`, `lucrative_store_closed.html` — all confirmed
  - ✅ Warehouses API has no real privilege check — confirmed
  - ✅ GraphQL: 12 queries + 4 mutations = 16 operations — exactly correct
  - ✅ SRA: 21 entities — exactly correct

#### Gaps Found
1. **MISSING ENTITY: `Options`** — Full CRUD entity at `/api/options` (manages product options). Has `index()`, `create()`, `update()`, `delete()`, `privileges()` methods. Completely undocumented in the audit body.
2. **MISSING ENTITY: `Exceptions`** — Full CRUD entity at `/api/exceptions` (manages catalog exceptions/price overrides). Has all CRUD methods. Completely undocumented.
3. **v2.0 directory not mentioned** — `app/Tygh/Api/Entities/v20/` contains `Products.php` and `Users.php` (2 entities). Audit mentions v1.0 and v2.1 but omits v2.0.
4. **v1.0 count off by 1** — Audit says 14, actual is 15.
5. **Entity count summary table errors** — Claims 18 core REST entities but there are 24 PHP files. The 6 "uncounted" ones include Options and Exceptions (entirely undocumented) plus Auth, AuthTokens, Vendors, and Warehouses (documented as endpoints but not counted in the tally).
6. **CheckoutApi_bkp.php** — Backup file in Smart App entities directory. If the framework auto-discovers it, `/sapi/checkout_api_bkp` could be an unintended extra endpoint. Not mentioned in audit.

#### Security Verdict
**All 8 security findings confirmed against source.** The admin backdoor and exposed adminer.php are critical. The Clover credentials and phpinfo exposure are high severity.

---

### 2. AEPTFGV2 — Score: 9/10 ✅ Very Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/AEPTFGV2/`  
**Stack:** Express.js (TypeScript) + React, Prisma, PostgreSQL, Netlify

#### What's Correct
- All **24 registered routes** documented — no missed endpoints, no phantom endpoints
- "No auth" claim **CONFIRMED** — zero auth middleware, no JWT/session/OAuth/API key validation
- Passwordless founder auth **CONFIRMED** — `POST /api/founder/auth` only requires email, returns full profile
- `interactions.ts` dead code **CONFIRMED** — exports `getInteractions` and `getStats` but never imported
- Credits-config JSON file **CONFIRMED** — exists at `server/data/credits-config.json` (2978 bytes)
- CORS wide open: `app.use(cors())` — confirmed
- No rate limiting — confirmed
- All endpoint paths, methods, params, and response shapes verified accurate

#### Gaps Found
1. **MISSING DEAD CODE: `investors.ts`** — Exports `getInvestors` and `getInvestorById` but neither is imported in `index.ts`. The functional versions come from `investors-cluster.ts` and `get-investor.ts` respectively. The audit only mentions `interactions.ts` as dead code.

#### Security Verdict
All 5 security concerns confirmed. No auth + passwordless email lookup + CORS wide open + no rate limiting + no input sanitization = fully open API.

---

### 3. AEP-TFG — Score: 8/10 ✅ Mostly Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/AEP-TFG/`  
**Stack:** Express.js 4.x + TypeScript, React 18, Prisma, PostgreSQL

#### What's Correct
- ~49 endpoints documented — count is approximately correct (actual: ~49-50 unique accessible)
- "No auth" claim **CONFIRMED** — zero auth middleware in either `app.ts` or `index.ts`
- CORS `origin: "*"` with `credentials: true` — confirmed
- No input sanitization — POST `/api/investors` passes `req.body` directly to Prisma `create()`
- 22 debug endpoints **CONFIRMED** — all present in `database.ts`, all under `/api/debug/`
- Raw SQL endpoints confirmed: `POST /api/debug/raw-create-match` executes `CREATE TABLE` + `INSERT` via raw SQL
- GET requests with side effects confirmed: `setup-match`, `clean-artificial-matches`, `test-write-ben-rating`, `insert-match` — all perform INSERT/UPDATE/DELETE/CREATE via GET
- Hardcoded credentials in `AuthContext.tsx` confirmed: `admin123` and `kevin123` present
- Two server entry points (app.ts port 8090, index.ts createServer factory) — correctly documented
- Progression tracking uses in-memory Map — confirmed (not database-backed)

#### Gaps Found
1. **INCORRECT: `GET /api/test/db` listed as live endpoint** — `testRouter` is imported in `index.ts` line 14 but **never mounted** with `app.use()`. This endpoint is dead code and should be removed or marked as unreachable.
2. **MISLEADING: `GET /api/check-ben-rating/:investorName/:companyName`** (from `check-rating.ts`) — In `app.ts`, `checkRatingRouter` is mounted AFTER `databaseRouter`, and both define `GET /check-ben-rating/:param1/:param2`. Express matches the first registered router, so the `database.ts` version (numeric IDs) always wins. The `check-rating.ts` version is effectively shadowed. In `index.ts`, `checkRatingRouter` is not mounted at all. This route is dead code in practice.
3. **MISSED CREDENTIALS: 3 additional hardcoded passwords** — Audit only mentions `admin123` and `kevin123`. Source also contains:
   - `aep123` (AEP Admin user)
   - `viewer123` (Sarah Viewer)
   - `demo123` (in `CompanyAuth.tsx`, line 46 — `company@techflow.com`)
4. **INCOMPLETE: Root-level route exposure** — Audit notes `/investors` and `/founders` as accessible at root via `index.ts`, but doesn't explain that `app.use("/", databaseRouter)` means **ALL 39 database.ts routes** are accessible without the `/api` prefix via the `createServer()` variant.

#### Security Verdict
All major security findings confirmed. The 22 debug endpoints with data manipulation via GET requests is a severe REST violation and CSRF risk. The 5 hardcoded credentials (audit found 2, I found 3 more) in client-side code is a significant exposure.

---

### 4. Nickl.IQ — Score: 10/10 ✅ Fully Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/Nickl.IQ/`  
**Stack:** Express.js (TypeScript) + Vite SPA, MariaDB, Stripe, AWS Bedrock

#### What's Correct
- All **8 endpoints** documented and verified — no missed, no phantom
- Stripe test key hardcoded in **4 files** — confirmed: `create-subscription.ts:6`, `get-subscription.ts:6`, `update-subscription.ts:6`, `attach-payment-method.ts:6`
- "No auth" claim **CONFIRMED** — only middleware is `cors()`, `express.json()`, `express.urlencoded()`
- Vercel deployment config **CONFIRMED** — `vercel.json` rewrites all routes to `/api`; Vercel entry only exposes `GET /` and `GET /products`
- AWS Bedrock client-side service **CONFIRMED** — `client/services/bedrockService.js` uses `BedrockAgentRuntimeClient`, agent alias `7JYVRHWMFR` hardcoded
- EmailJS confirmed in startup-modal.tsx
- ipapi.co fetch confirmed
- `api-example/send-notification.js` confirmed as standalone reference (not wired to any route)
- All response shapes, params, and error codes verified accurate

#### Gaps Found
**None.** This is the most accurate audit in the set.

#### Security Verdict
All 7 security concerns confirmed. The Stripe secret key in source is the most critical finding — anyone with repo access can perform Stripe operations. The `GET /api/get-subscription?customerEmail=any@email.com` data exposure is a major privacy risk.

---

### 5. Pyromart-Products — Score: 9/10 ✅ Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/Pyromart-Products/`

#### Verification
- 3 GET endpoints confirmed: `/api/products/`, `/api/brands/`, `/api/categories/` — match `firework/urls.py`
- 2 admin CSV import/export endpoints confirmed
- Django 4.0.4 + DRF 3.13.1 stack confirmed
- URL config verified against source

#### Gaps
- Minor: No mention of whether DRF has any throttling or permission classes configured

---

### 6. CustomerApp — Score: 8.5/10 ✅ Mostly Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/CustomerApp/`

#### Verification
- React Native consumer app — confirmed, no own API endpoints
- Base URL `https://dev.pyromart.com` — confirmed
- Hardcoded Basic Auth credentials `vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0` — confirmed in `config.js`
- 27 API entity constants in `config.js`, audit lists 28 entities

#### Gaps
1. **Count discrepancy: 28 vs 27** — Audit lists `SocialLoginApi` in the consumed endpoints table, but this entity does NOT appear in `config.js`. It may exist in the Smart App API but CustomerApp doesn't reference it in its config file.
2. **PAGES_API value mismatch** — Config says `'Pages'` but audit says `PagesApi`. Minor naming discrepancy.

---

### 7. VendorApp — Score: 9/10 ✅ Accurate

**Source:** `/root/clawd-prometheus/nickl-analysis/VendorApp/`

#### Verification
- React Native vendor app — confirmed, no own API endpoints
- 15 Vn* API constants + 1 `/user/registerUser` = 16 entities in `ApiConstants.js`
- Audit lists 17 entities — the 17th is `FORGOT_PASSWORD = 'VnLoginApi/99'` which is a sub-path of VnLoginApi, not a separate entity
- Hardcoded credentials confirmed: `vendorapi@gmail.com` with password/API key

#### Gaps
- Minor: `FORGOT_PASSWORD` is a sub-path of `VnLoginApi` (value: `VnLoginApi/99`), not a standalone entity. Counting it as a separate entity is slightly misleading.

---

### 8. Builder-echo-hub — Score: 10/10 ✅ Accurate

Frontend-only Vite app. No server, no API. Confirmed.

---

### 9. builder-quantum-haven — Score: 10/10 ✅ Accurate

Builder.io scaffold. 2 boilerplate endpoints (`/api/ping`, `/api/demo`). Source confirmed identical to audit.

---

### 10. devops — Score: 10/10 ✅ Accurate

Ansible deployment configs. No API endpoints. Confirmed — contains playbooks, inventory, SSH config only.

---

### 11. DillPixelPOS — Score: 10/10 ✅ Accurate

React Native POS app consuming Paytrace external API. No own endpoints, no server directory. Confirmed.

---

### 12. GalaxyDash — Score: 10/10 ✅ Accurate

Builder.io scaffold, identical structure to builder-quantum-haven. 2 boilerplate endpoints confirmed. Source code matches audit exactly.

---

### 13. LZB-Dashboard — Score: 10/10 ✅ Accurate

Python Streamlit dashboard. No API endpoints. Confirmed — `scripts/03_dashboard.py` uses Streamlit, no server dir.

---

### 14. LZB-Dashboard-Web — Score: 10/10 ✅ Accurate

Next.js app with single `/api/chat` endpoint. Source confirmed — `src/app/api/chat/route.ts` uses AWS Bedrock `InvokeAgentCommand`, streaming response, env vars for AWS credentials.

---

### 15. mobile — Score: 10/10 ✅ Accurate

React Native Expo app consuming Smart API + Authorize.net. No own endpoints. Confirmed.

---

### 16. mobile-POS — Score: 10/10 ✅ Accurate

React Native + RTK Query POS app consuming Smart API. No own endpoints. Confirmed.

---

### 17. NicklpayDash — Score: 10/10 ✅ Accurate

Empty repository (only `.git` directory). Confirmed — no code, no branches, no commits.

---

### 18. nicklpay-digital-assistant — Score: 10/10 ✅ Accurate

React (CRA) frontend-only app. AWS Bedrock client-side. No server directory, no API endpoints. Confirmed.

---

### 19. tab-POS — Score: 10/10 ✅ Accurate

React Native Expo tablet POS. No own endpoints, consumes Smart API. Confirmed — no server dir.

---

### 20. web-POS — Score: 10/10 ✅ Accurate

React Native Expo web POS. No own endpoints, consumes Smart API. Confirmed — no server dir.

---

## Security Findings Summary

All security findings from the audit have been independently verified against source code:

| Finding | Repo | Severity | Verified |
|---------|------|----------|----------|
| Admin backdoor (`let_me_2332jsd` + `user_id`) | pyromart | **CRITICAL** | ✅ Confirmed |
| Adminer.php exposed in web root | pyromart | **CRITICAL** | ✅ Confirmed |
| info.php (phpinfo) exposed | pyromart | HIGH | ✅ Confirmed |
| Hardcoded Clover API credentials in config.php | pyromart | HIGH | ✅ Confirmed |
| Diagnostic scripts in web root (smtp.php, email.php, img1.php) | pyromart | MEDIUM | ✅ Confirmed |
| Warehouses API no privilege check | pyromart | MEDIUM | ✅ Confirmed |
| Stripe test key hardcoded in 4 source files | Nickl.IQ | **CRITICAL** | ✅ Confirmed |
| No auth on any endpoint (billing data exposed) | Nickl.IQ | **CRITICAL** | ✅ Confirmed |
| Customer billing data exposure via email lookup | Nickl.IQ | HIGH | ✅ Confirmed |
| No auth on any endpoint | AEPTFGV2 | **CRITICAL** | ✅ Confirmed |
| Passwordless founder auth (email-only) | AEPTFGV2 | HIGH | ✅ Confirmed |
| No auth on any endpoint | AEP-TFG | **CRITICAL** | ✅ Confirmed |
| 22 debug endpoints with data manipulation via GET | AEP-TFG | **CRITICAL** | ✅ Confirmed |
| Raw SQL execution endpoints | AEP-TFG | **CRITICAL** | ✅ Confirmed |
| Hardcoded credentials in client code | AEP-TFG | HIGH | ✅ Confirmed (audit found 2, I found 5 total) |
| Hardcoded API credentials in mobile apps | CustomerApp, VendorApp | MEDIUM | ✅ Confirmed |
| CORS wide open on all Express apps | All Express repos | HIGH | ✅ Confirmed |
| No rate limiting on any Express app | All Express repos | MEDIUM | ✅ Confirmed |

---

## Gaps Found (Consolidated)

| # | Repo | Gap | Severity |
|---|------|-----|----------|
| 1 | pyromart | `Options` entity (full CRUD) entirely undocumented | Medium |
| 2 | pyromart | `Exceptions` entity (full CRUD) entirely undocumented | Medium |
| 3 | pyromart | v2.0 directory (2 entities) not mentioned | Low |
| 4 | pyromart | Entity count summary table has arithmetic errors | Low |
| 5 | pyromart | `CheckoutApi_bkp.php` backup file may be routable | Low |
| 6 | AEPTFGV2 | `investors.ts` dead code not identified | Low |
| 7 | AEP-TFG | `GET /api/test/db` listed as live but is dead code (testRouter never mounted) | Medium |
| 8 | AEP-TFG | `check-ben-rating/:name/:name` from check-rating.ts is shadowed/unreachable | Low |
| 9 | AEP-TFG | 3 additional hardcoded credentials missed (aep123, viewer123, demo123) | Medium |
| 10 | AEP-TFG | Root-level route exposure understated (ALL 39 routes, not just 2) | Low |
| 11 | CustomerApp | 28 entities claimed, 27 in source (SocialLoginApi not in config.js) | Low |
| 12 | CustomerApp | PAGES_API value is `'Pages'` not `PagesApi` | Trivial |
| 13 | VendorApp | FORGOT_PASSWORD counted as separate entity (it's a sub-path of VnLoginApi) | Trivial |

---

## Recommendations

1. **pyromart:** Add `Options` and `Exceptions` endpoints to the audit body with full CRUD documentation. Fix the entity count summary table (24 core REST entities, not 18). Add v2.0 directory mention.
2. **AEPTFGV2:** Add `investors.ts` to the dead code section alongside `interactions.ts`.
3. **AEP-TFG:** Remove or mark `GET /api/test/db` as unreachable dead code. Update hardcoded credentials section to include all 5 passwords. Clarify root-level route exposure in `index.ts`.
4. **CustomerApp:** Remove `SocialLoginApi` from consumed endpoints table (not referenced in config.js) or add a note that it's available in the Smart API but not consumed by this app. Fix entity count to 27.
5. **General:** All Express apps need authentication, rate limiting, and CORS lockdown. The Stripe key in Nickl.IQ must be moved to an environment variable immediately. The pyromart admin backdoor must be removed.
6. **Nice-to-have:** Document whether `CheckoutApi_bkp.php` in pyromart's Smart App entities is auto-discovered by the framework (potential unintended endpoint).

---

## Verdict

The audit suite is high quality — **8/10 overall**. The 4 priority repos are deeply and accurately documented with correct security findings. The 16 secondary repos are correctly classified (consumer apps, scaffolds, infra configs). The gaps found are mostly count discrepancies and 2 genuinely missed API entities in pyromart. No false security findings were discovered — every security claim was verified as real against source code.

The most critical finding across the entire portfolio is the pyromart admin backdoor (`let_me_2332jsd`), which provides unauthenticated admin access to any user account. This should be remediated immediately.

---

*Review by Orion ⭐ — 2026-07-07*