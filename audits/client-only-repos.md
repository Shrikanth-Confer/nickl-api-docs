# Client-Only Repos — API Consumption Audit

## Overview
These repos have **no backend API endpoints** — they only consume external APIs as clients. All API calls target the Pyromart backend at `https://dev.pyromart.com` (or `https://www.pyromart.com` for production).

- **Scanned:** 2026-07-07
- **Common backend:** Pyromart (CS-Cart / custom API at `dev.pyromart.com`)

---

## CustomerApp (React Native)

### Overview
- **Stack:** React Native (JavaScript)
- **Base URL:** `https://dev.pyromart.com`
- **Auth:** Basic Auth (`username:apiKey` base64-encoded) — credentials hardcoded in config
- **API Format:** CS-Cart style — `sapi.php?_d={endpoint}`

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `/sapi.php?_d=LoginApi` | User login |
| GET | `/sapi.php?_d=SignupApi` | User registration |
| GET | `/sapi.php?_d=HomepageApi` | Home page data |
| GET | `/sapi.php?_d=OrderListApi` | Order list |
| GET | `/sapi.php?_d=OrderDetailApi` | Order details |
| GET | `/sapi.php?_d=OrderHistoryApi` | Order history |
| GET | `/sapi.php?_d=ProductsApi` | Product listing |
| GET | `/sapi.php?_d=WishlistApi` | Wishlist management |
| GET | `/sapi.php?_d=ReviewsApi` | Product reviews (with params: `user_id`, `lang_code`, `currency_code`, `object_id`, `object_type`) |
| GET | `/sapi.php?_d=CategoryListApi` | Category listing |
| GET | `/sapi.php?_d=SearchApi` | Product search |
| GET | `/sapi.php?_d=CartApi` | Cart operations |
| GET | `/sapi.php?_d=ProfilesApi` | User profile |
| GET | `/sapi.php?_d=AddressesApi` | Address management |
| GET | `/sapi.php?_d=CheckoutApi` | Checkout flow |
| GET | `/sapi.php?_d=FiltersApi` | Product filters |
| GET | `/sapi.php?_d=VendorCommunicationApi` | Vendor messaging |
| GET | `/sapi.php?_d=OtpLoginApi` | OTP-based login |
| GET | `/sapi.php?_d=WalletApi` | Wallet operations |
| GET | `/sapi.php?_d=RewardPointsApi` | Reward points |
| GET | `/sapi.php?_d=ScanQrCodeApi` | QR code scanning |
| GET | `/sapi.php?_d=VendorApi` | Vendor details |
| GET | `/sapi.php?_d=AuctionApi` | Auction listings |
| GET | `/sapi.php?_d=VendorsProductGrid` | Vendor product grid |
| GET | `/sapi.php?_d=EcGeofenceApi` | Geofence checking |
| GET | `/sapi.php?_d=VendorsApi` | Vendor listing |
| GET | `/sapi.php?_d=Pages` | CMS pages |

### Notes
- All endpoints use the CS-Cart `sapi.php` gateway with `_d=` dispatch parameter.
- Auth credentials are hardcoded: `vendorapi@gmail.com` / `13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`.
- Geolocation params (`ec_lat`, `ec_lng`) are passed to the reviews API.
- Default language: `en`, default currency: `USD`.

---

## DillPixelPOS (React Native POS)

### Overview
- **Stack:** React Native (JavaScript)
- **Base URL:** Configured via global variables `jsonApiRoot` and `traditionalApiRoot` (not found in repo — set at runtime/device level)
- **Auth:** Not visible in code (likely token-based via global config)

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `{jsonApiRoot}/v1/transactions/sale` | Process sale transaction |
| POST | `{jsonApiRoot}/v1/transactions/authorization` | Authorization-only transaction |
| POST | `{traditionalApiRoot}/default.pay` | Traditional payment processing |
| GET | `{jsonApiRoot}/v1/transactions/export/by_date_range` | Export transactions by date range |
| POST | `{jsonApiRoot}/v1/transactions/void` | Void a transaction |
| POST | `{jsonApiRoot}/v1/transactions/email_receipt` | Email a receipt |
| POST | `{jsonApiRoot}/v1/customer/delete` | Delete a customer |
| GET | `{jsonApiRoot}/v1/customer/export` | Export customers |
| POST | `{jsonApiRoot}/v1/customer/create_from_transaction` | Create customer from transaction |
| POST | `{jsonApiRoot}/v1/password/change` | Change password |

### Notes
- This is a payment card terminal POS app — the API is a payment gateway (EMV card processing).
- `commands.js` contains raw EMV/ISO 7816 command sequences for card reader hardware interaction.
- The `jsonApiRoot` and `traditionalApiRoot` globals are injected at runtime (likely from device settings or a config endpoint).
- No API client files in a dedicated `api/` directory — fetches are inline in view components.

---

## VendorApp (React Native)

### Overview
- **Stack:** React Native (JavaScript) + Axios
- **Base URL:** `https://dev.pyromart.com/api/`
- **Auth:** Basic Auth — base64-encoded `username:password` in Authorization header, plus `api_key` header
- **API Client files:** `src/api/ApiConstants.js`, `src/api/CommonManager.js`, `src/api/CommonService.js`, `src/api/UploadManager.js`, `src/api/UploadService.js`

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/user/registerUser` | Register a new user |
| PUT | `VnLoginApi/99` | Forgot password |
| POST | `VnLoginApi` | Vendor login |
| GET | `VnProductsApi` (paginated URL) | Product list (with pagination URL) |
| POST | `VnProductsApi` | Delete product |
| GET | `VnOrdersListApi` (paginated URL) | Orders list |
| GET | `VnOrderApi` (with ID) | Order details |
| POST | `VnOrderApi` | Change order status |
| GET | `VnStartApi` (paginated URL) | App startup data |
| GET | `VnDashboardApi` (paginated URL) | Dashboard data |
| GET | `VnCommunicationApi` (paginated URL) | Communication/messages list |
| POST | `VnCommunicationApi` | Send message |
| GET | `VnProfileApi` (paginated URL) | Profile data blocks |
| POST | `VnProfileApi` | Update profile |
| GET | `VnCompanyApi` (paginated URL) | Company profile blocks |
| POST | `VnCompanyApi` | Update company profile |
| GET | `VnSignupApi` (paginated URL) | Signup form blocks |
| POST | `VnSignupApi` | Signup user |
| GET | `VnProductApi` (paginated URL) | Product sections |
| GET | `VnCategoriesApi` (paginated URL) | Category list |
| POST | `VnProductApi` | Update product |
| POST | `VnOtpLoginApi` (with URL) | Send OTP |
| PUT | `VnOtpLoginApi` (with URL) | Verify OTP |
| GET | `VnProductOption` (paginated URL) | Product options blocks |
| POST | `VnProductOption` | Update product option |
| PUT | `VnProductOption` (with URL) | Delete product option |
| POST | `VnUploadFile` | Upload image file (multipart/form-data) |

### Notes
- Two Axios clients: `CommonManager` (JSON content type) and `UploadManager` (multipart/form-data for file uploads).
- Credentials hardcoded: `vendorapi@gmail.com` / `13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`.
- Token is base64-encoded `username:password` — not a JWT, it's static Basic Auth.
- 30s timeout on JSON client, 60s on upload client.
- Many endpoints accept a dynamic URL parameter (for pagination), constructed at call site.

---

## mobile (React Native)

### Overview
- **Stack:** React Native + Redux Toolkit Query (RTK Query) + Axios
- **Base URL:** `https://dev.pyromart.com` (from Expo manifest `extra.baseUrl`)
- **Auth:** Bearer token (JWT) stored in AsyncStorage, passed as `Authorization: Bearer {token}`
- **API Client files:** `api/BaseQuery.ts`, `api/index.ts`, `api/meta.ts`, `api/model/base.model.ts`

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `pos/users/{id}/meta` | Get user metadata |
| GET | `pos/warehouses/{id}/meta` | Get warehouse metadata |

### Notes
- Uses RTK Query with a custom `axiosBaseQuery` — only `metaApi` is registered.
- Token refresh: on 403, the client attempts a GET to the same URL to refresh the token (unusual pattern — likely a misconfiguration or custom refresh endpoint).
- All paths are relative to base URL (e.g., `https://dev.pyromart.com/pos/users/{id}/meta`).
- Only 2 endpoints defined — this is a minimal/scaffold app or many endpoints are in other RTK Query slices not in the `api/` directory.

---

## mobile-POS (React Native POS)

### Overview
- **Stack:** React Native + Redux Toolkit Query (RTK Query) + Axios
- **Base URL:** `https://dev.pyromart.com` (hardcoded in env utils)
- **Auth:** Bearer token (JWT) from AsyncStorage, with 403 refresh-token retry logic
- **API Client files:** `src/api/BaseQuery.ts`, `src/api/index.ts`, `src/api/meta.ts`, `src/api/products.ts`, `src/api/categories.ts`, `src/api/order.ts`, `src/api/model/base.model.ts`

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| GET | `pos/users/{id}/meta` | Get user metadata |
| GET | `pos/warehouses/{id}/meta` | Get warehouse metadata |
| GET | `pos/warehouses` | List all warehouses |
| GET | `pos/users/{id}` | Get user data |
| PUT | `pos/users/{id}/meta/selected_warehouse` | Change selected warehouse |
| PUT | `pos/warehouses/{id}/meta/askForTips` | Toggle ask-for-tip setting |
| PUT | `pos/warehouses/{id}/meta/tip` | Change tip setting |
| PUT | `pos/warehouses/{id}/meta/tipOptions` | Update tip options |
| PUT | `pos/warehouses/{id}/meta/taxes` | Update tax settings |
| GET | `pos/auth/refresh/` | Refresh auth token |
| GET | `pos/warehouses/{id}/products` | List warehouse products (cached) |
| PUT | `pos/warehouses/{warehouse_id}/products/{id}` | Edit product price |
| GET | `pos/warehouses/{id}/categories` | List warehouse categories (cached) |
| POST | `pos/checkout/order` | Create/submit an order |
| GET | `pos/warehouses/{warehouseId}/orders/{id}` | Get order by ID |
| GET | `pos/warehouses/{id}/orders` | List warehouse orders |

### Notes
- Four RTK Query API slices: `metaApi`, `productsApi`, `categoriesApi`, `orderApi`.
- Custom `BaseQuery` with AsyncStorage caching — uses `cache` key to persist responses locally with `{user_id}-{cache}` keys.
- 403 handling: retries the same request (acting as a token refresh), and if that also fails, falls back to cached data.
- JWT token decoded via `convertJWT` to extract `user_id` for cache keys.
- Content type switches between `application/json` and `text/plain;charset=UTF-8` based on `type` parameter.

---

## tab-POS (React Native POS)

### Overview
- **Stack:** React Native + React Context + Fetch API (no RTK Query)
- **Base URL:** `https://www.pyromart.com` (production URL, from `constants/config.tsx`)
- **Auth:** Bearer token (JWT) from SecureStore/AsyncStorage, with 403 refresh logic
- **API Pattern:** Custom `useFetch` hook with AsyncStorage caching and silent sync

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `pos/auth` | Login (body: `{ login, password }`) |
| GET | `pos/auth/refresh` | Refresh token (on 403) |
| GET | `pos/users/{user_id}/meta` | Get user metadata (selected warehouse) |
| PUT | `pos/users/{user_id}/meta/selected_warehouse` | Set selected warehouse |
| GET | `pos/warehouses/{warehouse}/products` | List warehouse products |
| GET | `pos/warehouses/{warehouse}/categories` | List warehouse categories |

### Notes
- Base URL is `https://www.pyromart.com` (production), not `dev.pyromart.com` — unlike the mobile apps.
- `useFetch` hook is the central API client — all calls go through it. URLs starting with `/` are appended to `{baseUrl}/pos`.
- `{{WAREHOUSE}}` placeholder in URLs is replaced at runtime with the user's selected warehouse ID.
- Auth token stored in SecureStore (expo-secure-store) with AsyncStorage fallback.
- 403 response triggers token refresh via `pos/auth/refresh`; if refresh fails, user is signed out.
- `useOrder` hook is local-only (cart state management) — no order submission API call visible in hooks.
- `useCombinedSync` is a UI utility for aggregating fetch statuses, not an API call.

---

## web-POS (React Native POS)

### Overview
- **Stack:** React Native + React Context + Fetch API (identical architecture to tab-POS)
- **Base URL:** Not found in `constants/config` — likely configured at build/deploy time
- **Auth:** Bearer token (JWT) from SecureStore/AsyncStorage, with 403 refresh logic
- **API Pattern:** Custom `useFetch` hook (same codebase as tab-POS)

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `pos/auth` | Login (body: `{ login, password }`) |
| GET | `pos/auth/refresh` | Refresh token (on 403) |
| GET | `pos/users/{user_id}/meta` | Get user metadata (selected warehouse) |
| PUT | `pos/users/{user_id}/meta/selected_warehouse` | Set selected warehouse |
| GET | `pos/warehouses/{warehouse}/products` | List warehouse products |
| GET | `pos/warehouses/{warehouse}/categories` | List warehouse categories |

### Notes
- **Codebase is nearly identical to tab-POS** — same hook structure (`useFetch`, `useAuth`, `useProducts`, `useCategories`, `useOrder`, etc.), same patterns.
- The `constants/config` file was not found at expected path — base URL is likely injected via Expo constants or environment config.
- `useFetch` uses `posUrl = baseUrl + "/pos"` as the base for all API calls.
- Same `{{WAREHOUSE}}` URL templating and SecureStore/AsyncStorage token management as tab-POS.
- Likely a web-targeted build of the same POS application (hence "web-POS").

---

## LZB-Dashboard (Python scripts only)

### Overview
- **Stack:** Python scripts (data processing/forecasting)
- **Base URL:** N/A
- **Auth:** N/A

### Consumed Endpoints
**None.** No API calls found in the codebase.

### Notes
- `main.py` contains only a "Hello from lzb!" print statement — this is a scaffold/placeholder.
- `scripts/` directory contains data processing scripts: `01_merge.py`, `02_forecasting.py`, `03_dashboard.py`, `utils.py`.
- This is a local data analysis pipeline (Pandas-based forecasting) — no web server, no API endpoints, no external API consumption visible.
- Data is likely loaded from local files (CSV/Excel) and processed for the LZB-Dashboard-Web frontend.

---

## LZB-Dashboard-Web (Next.js frontend only)

### Overview
- **Stack:** Next.js (App Router) + React + TypeScript
- **Base URL:** N/A (serves its own Next.js API route for chatbot)
- **Auth:** AWS credentials (for Bedrock agent invocation)

### Consumed Endpoints

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/api/chat` (self-hosted Next.js route) | Chatbot — invokes AWS Bedrock Agent |
| GET | `/data/meta.json` (static) | Load dashboard metadata |
| GET | `/data/sales.json` (static) | Load sales data |
| GET | `/data/forecasts.json` (static) | Load forecast data |

### Notes
- The `/api/chat` route is a **Next.js serverless API route** (not a separate backend) — it proxies requests to AWS Bedrock Agent Runtime (`InvokeAgentCommand`).
- AWS Bedrock agent is configured via env vars: `BEDROCK_AGENT_ID`, `BEDROCK_AGENT_ALIAS_ID`, `AWS_REGION`, `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`.
- Chat responses support embedded `<chart>...</chart>` blocks parsed as JSON for chart rendering.
- Sales/forecast/meta data is loaded from **static JSON files** in the `/public/data/` directory — not from an external API.
- This repo has one internal API endpoint (`/api/chat`) but **no external backend API endpoints** — it's a self-contained Next.js app with static data.

---

## NicklpayDash (empty/no backend)

### Overview
- **Stack:** N/A
- **Base URL:** N/A
- **Auth:** N/A

### Consumed Endpoints
**None.** Repo appears empty or contains no source code.

### Notes
- No files found (excluding `.git/` and `node_modules/`).
- Likely a placeholder or abandoned project.

---

## devops (infra only)

### Overview
- **Stack:** Ansible playbooks + SSH configs
- **Base URL:** N/A
- **Auth:** N/A

### Consumed Endpoints
**None.** Infrastructure/deployment configuration only.

### Notes
- Contains Ansible inventory (`hosts.ini`), SSH config (`web.ssh.config`), and playbooks:
  - `ops-bastion.yml` — bastion host setup
  - `prod-ami-builder.yml` — AMI builder
  - `prod-be.yml` — production backend
  - `prod-admin.yml` — production admin
- No application code, no API clients, no API endpoints.
- This repo manages server infrastructure, not application logic.

---

## Summary: All Client-Only API Consumption

| Repo | Backend | Auth Style | # Endpoints Consumed |
|------|---------|------------|---------------------|
| CustomerApp | Pyromart (CS-Cart `sapi.php`) | Basic Auth (hardcoded) | ~24 |
| DillPixelPOS | Payment gateway (external) | Runtime config | ~10 |
| VendorApp | Pyromart (`/api/` Vn* endpoints) | Basic Auth (hardcoded) | ~26 |
| mobile | Pyromart (`pos/` REST) | Bearer JWT (AsyncStorage) | 2 |
| mobile-POS | Pyromart (`pos/` REST) | Bearer JWT (AsyncStorage + cache) | 16 |
| tab-POS | Pyromart (`pos/` REST) | Bearer JWT (SecureStore) | 6 |
| web-POS | Pyromart (`pos/` REST) | Bearer JWT (SecureStore) | 6 |
| LZB-Dashboard | None | N/A | 0 |
| LZB-Dashboard-Web | Self (Next.js) + AWS Bedrock | AWS credentials | 4 (1 dynamic + 3 static) |
| NicklpayDash | None | N/A | 0 |
| devops | None | N/A | 0 |