# Pyromartinc Repository Inventory & Initial API Audit

**Date:** 2026-07-07  
**Auditor:** Prometheus 🔥 (with Orion ⭐)  
**Scope:** All 20 repositories in the `pyromartinc` GitHub organization  
**Objective:** Uncover all API endpoints and assess documentation feasibility

---

## Repository Overview

| # | Repository | Size | Framework | API Endpoints | Status |
|---|-----------|------|-----------|---------------|--------|
| 1 | **pyromart** | 1.1 GB | PHP (CS-Cart) | **119+ endpoints** (REST API via `api.php` + Smart API via `sapi.php`) | 🔴 Major — needs deep analysis |
| 2 | **AEPTFGV2** | 2.1 MB | Express.js + Vite | **24 endpoints** | ✅ Fully mapped |
| 3 | **AEP-TFG** | 2.2 MB | Express.js + Vite + Prisma | **18 endpoints** | ✅ Fully mapped |
| 4 | **Nickl.IQ** | 1.8 MB | Express.js + Vite + Stripe | **8 endpoints** | ✅ Fully mapped |
| 5 | **GalaxyDash** | 1.1 MB | Express.js + Vite | **2 endpoints** (scaffold only) | ✅ Mapped |
| 6 | **builder-quantum-haven** | 1.5 MB | Express.js + Vite | **2 endpoints** (scaffold only) | ✅ Mapped |
| 7 | **LZB-Dashboard-Web** | 20 MB | Next.js | **1 endpoint** (Bedrock chat) | ✅ Mapped |
| 8 | **LZB-Dashboard** | 148 MB | Python (Streamlit) | **0** (data dashboard, no API) | ✅ N/A |
| 9 | **nicklpay-digital-assistant** | 1.5 MB | React (CRA) | **0** (frontend only, AWS Bedrock client) | ✅ N/A |
| 10 | **VendorApp** | 94 MB | React Native | **0** (consumes pyromart API) | ⚠️ API client only |
| 11 | **CustomerApp** | 114 MB | React Native | **0** (consumes pyromart API) | ⚠️ API client only |
| 12 | **mobile-POS** | 12 MB | React Native + Redux | **0** (consumes pyromart API) | ⚠️ API client only |
| 13 | **mobile** | 5.4 MB | Unknown | TBD | ⏳ Pending |
| 14 | **web-POS** | 19 MB | PHP | TBD | ⏳ Pending |
| 15 | **tab-POS** | 18 MB | PHP | TBD | ⏳ Pending |
| 16 | **DillPixelPOS** | 73 MB | Unknown | TBD | ⏳ Pending |
| 17 | **Builder-echo-hub** | 2.2 MB | Vite (frontend only) | **0** | ✅ N/A |
| 18 | **Pyromart-Products** | 636 KB | Unknown | TBD | ⏳ Pending |
| 19 | **devops** | 396 KB | Unknown | TBD | ⏳ Pending |
| 20 | **NicklpayDash** | 124 KB | Empty repo | **0** | ✅ N/A |

---

## Architecture Summary

The pyromartinc ecosystem is a **CS-Cart-based e-commerce platform** (pyromart.com) with:

### 1. Core Platform: `pyromart` (PHP / CS-Cart)
- **Base:** CS-Cart multi-vendor e-commerce platform
- **Two API entry points:**
  - `api.php` — Standard CS-Cart REST API (core entities)
  - `sapi.php` — Smart App API (mobile/external app endpoints)
- **API Pattern:** REST-like, entity-based routing
  - Each entity class extends `AEntity` and implements: `index()`, `show()`, `create()`, `update()`, `delete()`
  - HTTP methods map to: GET (list/show), POST (create), PUT (update), DELETE (delete)
  - Auth via HTTP Basic Auth with API key
  - Response format: JSON

### 2. Mobile Clients (React Native)
- **CustomerApp** — Consumer-facing mobile app
- **VendorApp** — Vendor-facing mobile app
- **mobile-POS** — Point-of-sale mobile app
- All three consume the Smart API (`sapi.php`) at `https://dev.pyromart.com`

### 3. Dashboard Applications (Express.js / Next.js)
- **AEPTFGV2** — Investor/founder matching platform (24 API endpoints, Express.js)
- **AEP-TFG** — Earlier version of the same (18 API endpoints, Express.js + Prisma)
- **Nickl.IQ** — SKU analytics + Stripe subscription platform (8 API endpoints, Express.js)
- **GalaxyDash** — Dashboard scaffold (2 endpoints — boilerplate)
- **builder-quantum-haven** — Dashboard scaffold (2 endpoints — boilerplate)
- **LZB-Dashboard-Web** — La-Z-Boy sales dashboard with AWS Bedrock chat (1 endpoint)

### 4. Data/Analytics
- **LZB-Dashboard** — Python Streamlit dashboard (no API, static data viz)
- **nicklpay-digital-assistant** — React frontend for AWS Bedrock (no backend API)

---

## API Endpoint Inventory

### A. pyromart — Core CS-Cart REST API (`api.php`)

**Base URL:** `https://dev.pyromart.com/api/`  
**Auth:** HTTP Basic Auth (`username:api_key`)  
**Pattern:** `api.php?_d=<entity_name>` or RESTful `/<entity_name>`

#### Core API Entities (24):
| Entity | Methods | Description |
|--------|---------|-------------|
| Auth | POST | Authentication/login |
| AuthTokens | GET, POST, DELETE | API token management |
| Blocks | GET | CMS blocks |
| Carts | GET, POST, PUT, DELETE | Shopping cart |
| Categories | GET, POST, PUT, DELETE | Product categories |
| Exceptions | — | Error handling |
| Features | GET, POST, PUT, DELETE | Product features |
| Languages | GET | Language management |
| Langvars | GET | Language variables |
| Options | GET, POST, PUT, DELETE | Product options |
| Orders | GET, POST, PUT | Order management |
| Pages | GET, POST, PUT, DELETE | CMS pages |
| Payments | GET, POST, PUT, DELETE | Payment methods |
| Products | GET, POST, PUT, DELETE | Product catalog |
| Settings | GET, PUT | Store settings |
| Shipments | GET, POST, PUT | Shipment tracking |
| Shippings | GET, POST, PUT, DELETE | Shipping methods |
| Statuses | GET | Order/product statuses |
| Stores | GET | Store listing |
| Taxes | GET, POST, PUT, DELETE | Tax configuration |
| Usergroups | GET, POST, PUT, DELETE | User groups |
| Users | GET, POST, PUT, DELETE | User management |
| Vendors | GET | Vendor listing |
| Warehouses | GET, POST, PUT, DELETE | Warehouse management |

#### v10 API (legacy, 15 entities):
Categories, Features, Languages, Langvars, Orders, Payments, Products, Settings, Shipments, Shippings, Statuses, Stores, Taxes, Users, Vendors

#### v20 API (2 entities):
Products, Users

### B. pyromart — Smart App API (`sapi.php`)

**Base URL:** `https://dev.pyromart.com/sapi.php?_d=<entity>`  
**Auth:** Token-based (Bearer token or Basic Auth)  
**Purpose:** Mobile app backend (CustomerApp, VendorApp, mobile-POS)

#### Smart App Entities (45):
AddNotificationUsersApi, Addofflinecart, Addtocart, Addtowishlist, CategoriesApi, CodAvailability, Comparison, Coupon, DynamicHomepage, EcContactVendor, EcPaymentNotification, EcProfilefields, EcRma, ExtendedDiscussion, ExtendedVendors, Extendedcategories, Extendedcheckout, Extendedorders, Extendedproducts, Extendedusers, Features, Filters, GetSearchSuggestion, Getwishlistproduct, Homepage, HomepageApi, HomepageProducts, IosDeviceToken, Login, MultipleProfiles, Notification, OrderTracker, ProductFeatures, Promocode, Promotions, SetLanguage, SmartAppChat, Sociallogin, Subscribe, VendorLandingPage, VendorStores, Vendors, VendorsPage, Viewcart

#### EC Smart App Entities (33):
AddressesApi, AuctionApi, CartApi, CategoryListApi, CheckoutApi, EcGeofenceApi, EcUploadFile, ExtProductsApi, FiltersApi, GiftCertificateApi, HomepageApi, LanguagesApi, LoginApi, OrderDetailApi, OrderHistoryApi, PagesApi, ProductListingApi, ProductsApi, ProfilesApi, ReviewsApi, RewardPointsApi, RmaApi, ScanQrCodeApi, SearchApi, SignupApi, SocialLoginApi, UploadPrescriptionApi, VendorApi, VendorCommunicationApi, VendorsApi, VendorsProductGrid, WishlistApi

**Smart API Total: 78 entities** (each typically supporting GET/POST/PUT/DELETE = ~200+ endpoint variations)

### C. AEPTFGV2 — Express.js API (24 endpoints)

**Base URL:** Vercel deployment  
**Auth:** Not implemented (open)  
**Database:** Supabase/Prisma

| Method | Path | Handler | Purpose |
|--------|------|---------|---------|
| GET | `/api/ping` | inline | Health check |
| GET | `/api/health` | healthCheck | Health check |
| GET | `/api/demo` | handleDemo | Demo |
| GET | `/api/founders` | getFounders | List founders |
| POST | `/api/founders` | addFounder | Create founder |
| PUT | `/api/founders/:founderId` | updateFounder | Update founder |
| GET | `/api/founders/:id` | getFounderById | Get founder by ID |
| GET | `/api/founders/:id/matches` | getFounderMatches | Get founder's investor matches |
| POST | `/api/founder/auth` | authenticateFounder | Founder authentication |
| GET | `/api/investors` | getInvestorsFromCluster | List investors from cluster |
| GET | `/api/investors/:id/matches` | getInvestorMatches | Get investor's matches |
| GET | `/api/investors-database` | getInvestorsDatabase | List investors database |
| POST | `/api/investors-database` | addInvestor | Add investor |
| GET | `/api/investors-database/:investorId` | getInvestorById | Get investor by ID |
| PUT | `/api/investors-database/:investorId` | updateInvestor | Update investor |
| GET | `/api/stats` | getStats | Platform statistics |
| PUT | `/api/matches/:matchId/rating` | updateMatchRating | Rate a match |
| PUT | `/api/investors-database/:investorId/temperature` | updateInvestorTemperature | Update investor temperature |
| PUT | `/api/founders/:founderId/ask` | updateFounderAsk | Update founder ask amount |
| GET | `/api/youtube-videos` | getYouTubeVideos | List YouTube videos |
| GET | `/api/deck-analysis/:gdriveFileId` | getDeckAnalysis | Get deck analysis |
| POST | `/api/ai/deck/analyze` | analyzePitchDeck | AI pitch deck analysis (multipart upload) |
| GET | `/api/credits-config` | getCreditsConfig | Get credits config |
| PUT | `/api/credits-config` | updateCreditsConfig | Update credits config |
| PUT | `/api/credits-config/:activity` | updateActivityCredit | Update activity credit |

### D. AEP-TFG — Express.js API (18 endpoints)

| Method | Path | Handler | Purpose |
|--------|------|---------|---------|
| GET | `/api/ping` | inline | Health check |
| GET | `/ping` | inline | Health check |
| GET | `/api/demo` | handleDemo | Demo |
| GET | `/api/progression` | getAllProgression | List all company progression |
| GET | `/api/progression/:companyId` | getCompanyProgression | Get company progression |
| POST | `/api/progression/:companyId` | initializeProgression | Initialize progression |
| PUT | `/api/progression/:companyId` | updateMultipleSteps | Update multiple steps |
| PUT | `/api/progression/:companyId/:step` | updateProgressionStep | Update single step |
| GET | `/investors` | databaseRouter | List investors |
| GET | `/investors/:id` | databaseRouter | Get investor by ID |
| POST | `/investors` | databaseRouter | Create investor |
| GET | `/founders` | databaseRouter | List founders |
| GET | `/interactions` | databaseRouter | List interactions |
| GET | `/test/connection` | databaseRouter | Test DB connection |
| GET | `/investor-matches/:investorId` | databaseRouter | Get investor matches |
| GET | `/debug/investor/:name` | databaseRouter | Debug investor |
| GET | `/debug/company/:name` | databaseRouter | Debug company |
| GET | `/debug/match/:investorId/:founderId` | databaseRouter | Debug match |
| GET | `/check-ben-rating/:investorName/:companyName` | checkRating | Check BEN rating |
| GET | `/test/db` | testRouter | Test DB |
| GET | `/simple-test` | simpleTestRouter | Simple test |

### E. Nickl.IQ — Express.js API (8 endpoints)

**Base URL:** Vercel deployment  
**Auth:** None  
**Database:** MariaDB  
**Payments:** Stripe (test key exposed in source)

| Method | Path | Handler | Purpose |
|--------|------|---------|---------|
| GET | `/api/ping` | inline | Health check |
| GET | `/api/demo` | handleDemo | Demo |
| POST | `/api/create-subscription` | handleCreateSubscription | Create Stripe subscription with 6-month trial |
| GET | `/api/get-subscription` | handleGetSubscription | Get subscription details by email |
| POST | `/api/attach-payment-method` | handleAttachPaymentMethod | Attach payment method to customer |
| POST | `/api/update-subscription` | handleUpdateSubscription | Update subscription SKU count |
| GET | `/api/products` | handleGetProducts | List products from MariaDB |
| GET | `/products` | handleGetProducts | List products (Vercel API) |

### F. LZB-Dashboard-Web — Next.js API (1 endpoint)

| Method | Path | Handler | Purpose |
|--------|------|---------|---------|
| POST | `/api/chat` | route.ts | AWS Bedrock agent chat (streaming) |

---

## Feasibility Assessment

### Can we do this in under a week?

**YES — with caveats.**

#### What we can document from repos alone (3-4 days):
1. ✅ All Express.js endpoints (AEPTFGV2, AEP-TFG, Nickl.IQ, GalaxyDash, builder-quantum-haven) — fully mapped
2. ✅ Next.js API routes (LZB-Dashboard-Web) — mapped
3. ✅ CS-Cart core API entities (24 entities, ~96 method variations) — mapped from source
4. ✅ Smart API entities (78 entities, ~300+ method variations) — entity names mapped, need to read each for full method documentation
5. ✅ Mobile app API consumption patterns (VendorApp, CustomerApp, mobile-POS) — mapped from API constants

#### What requires additional info (cannot determine from repos alone):
1. ⚠️ **Live API base URLs** — repos show `dev.pyromart.com` but production URL may differ
2. ⚠️ **Authentication details** — API keys are hardcoded in repos (test keys), production auth mechanism unclear
3. ⚠️ **Rate limiting / throttling** — not visible in source
4. ⚠️ **Response schemas** — can infer from source but can't verify without live API calls
5. ⚠️ **Webhooks** — Clover webhook file exists (`clover_webhook.txt`) but no webhook endpoint code found
6. ⚠️ **Payment gateway integrations** — multiple payment providers in `app/payments/` but their API endpoints are external, not pyromart's
7. ⚠️ **Server configuration** — nginx/Apache routing not in repos
8. ⚠️ **Database schema** — table structures referenced in code but no migration files

#### Estimated effort:
| Task | Effort | Days |
|------|--------|------|
| Map all 78 Smart API entity methods | 2 days | Days 1-2 |
| Document each endpoint (params, response, auth) | 1.5 days | Days 2-4 |
| Map remaining repos (web-POS, tab-POS, DillPixelPOS, mobile) | 0.5 days | Day 3 |
| Compile customer-ready documentation | 1 day | Day 5 |
| **Total** | **5 days** | **Under 1 week** ✅ |

### What we need from the customer:
1. Production API base URL (if different from `dev.pyromart.com`)
2. API credentials for live endpoint verification
3. Postman collection or API documentation if any exists
4. Confirmation: is `api.php` the public API and `sapi.php` the mobile app API?

---

## Security Concerns Found

⚠️ **Stripe test key exposed in Nickl.IQ source** (`sk_test_51RmfxtQKeX6mGcRWLPJvFMilScQeV0Y0ytDQiDrFOGO79O6JU4Rk4hQZYNLm7OBGYxcrtwAgVAqiHCwTIQXpIOiG00NwebLFj6`)  
⚠️ **VendorApp hardcoded credentials** (`vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`)  
⚠️ **CustomerApp hardcoded credentials** (same as VendorApp)

---

*This is a living document. Updates will be committed to the `orion/docs` branch as Orion completes per-repo deep scans.*