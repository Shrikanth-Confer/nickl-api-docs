# Mobile Apps — API Consumption Documentation

**Repositories:** `pyromartinc/mobile`, `pyromartinc/web-POS`, `pyromartinc/tab-POS`, `pyromartinc/VendorApp`, `pyromartinc/CustomerApp`, `pyromartinc/DillPixelPOS`

---

## Overview

The pyromartinc organization has 6 mobile/POS applications. None of them expose API endpoints — they are all **consumers** of the pyromart Smart API (`sapi.php`).

## Mobile App API Consumption

### `mobile` (React Native + Expo)
- **Base URL:** `https://dev.pyromart.com` (configurable via Expo manifest `extra.baseUrl`)
- **Auth:** Bearer token (stored in AsyncStorage)
- **API Client:** Custom `BaseQuery` using `fetch` + `axios`
- **Endpoints consumed:** `sapi.php?_d=<entity>` (same Smart API as CustomerApp)
- **External API:** Authorize.net (`https://api.authorize.net/xml/v1/request.api`) for payments

### `mobile-POS` (React Native + Redux Toolkit)
- **Base URL:** `https://dev.pyromart.com`
- **API Client:** RTK Query (`BaseQuery.ts`)
- **API Modules:** categories, order, products, meta
- **Auth:** Bearer token (AsyncStorage)

### `web-POS` (React Native / Expo)
- **Structure:** Similar to `mobile-POS` — uses same hooks and patterns
- **API:** Consumes pyromart Smart API

### `tab-POS` (React Native / Expo)
- **Structure:** Nearly identical to `web-POS` — same component/hook structure
- **API:** Consumes pyromart Smart API

### `VendorApp` (React Native)
- **Base URL:** `https://dev.pyromart.com/api/`
- **Auth:** Basic Auth (`vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`)
- **API Constants:** Defined in `src/api/ApiConstants.js`
- **Endpoints consumed:**
  - `VnLoginApi`, `VnSignupApi`, `VnOtpLoginApi` — Auth
  - `VnProductsApi`, `VnProductApi`, `VnProductOption` — Products
  - `VnOrdersListApi`, `VnOrderApi` — Orders
  - `VnDashboardApi` — Dashboard
  - `VnCommunicationApi` — Messaging
  - `VnProfileApi`, `VnCompanyApi` — Profile
  - `VnCategoriesApi` — Categories
  - `VnUploadFile` — File upload
  - `VnStartApi` — App initialization
  - `/user/registerUser` — Registration

### `CustomerApp` (React Native)
- **Base URL:** `https://dev.pyromart.com`
- **API Pattern:** `sapi.php?_d=<entity>`
- **Auth:** Bearer token
- **Endpoints consumed:** (see `config.js` for full list)
  - LoginApi, SignupApi, OtpLoginApi, SocialLoginApi — Auth
  - HomepageApi, ProductsApi, CategoryListApi, SearchApi — Browse
  - CartApi, CheckoutApi — Shopping
  - OrderListApi, OrderDetailApi, OrderHistoryApi — Orders
  - WishlistApi, ReviewsApi, RewardPointsApi — User features
  - ProfilesApi, AddressesApi — Profile
  - VendorCommunicationApi, VendorApi, VendorsApi, VendorsProductGrid — Vendor
  - EcGeofenceApi, ScanQrCodeApi, AuctionApi — Special features
  - GiftCertificateApi, PagesApi — Misc

### `DillPixelPOS` (React Native — Paytrace POS)
- **Purpose:** Point of Sale for DillPixel's Paytrace payment processing
- **Structure:** React Native with CardReader, BluetoothPairing, Customer management
- **API:** Consumes Paytrace payment API (not pyromart API)

---

## Summary Table

| App | Platform | API Source | Base URL |
|-----|----------|-----------|----------|
| mobile | React Native (Expo) | pyromart sapi.php | dev.pyromart.com |
| mobile-POS | React Native (RTK) | pyromart sapi.php | dev.pyromart.com |
| web-POS | React Native (Expo) | pyromart sapi.php | dev.pyromart.com |
| tab-POS | React Native (Expo) | pyromart sapi.php | dev.pyromart.com |
| VendorApp | React Native | pyromart api (Vn* entities) | dev.pyromart.com/api/ |
| CustomerApp | React Native | pyromart sapi.php | dev.pyromart.com |
| DillPixelPOS | React Native | Paytrace API | (external) |