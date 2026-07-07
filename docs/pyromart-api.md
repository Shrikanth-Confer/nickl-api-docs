# Pyromart — CS-Cart API Documentation

**Repository:** `pyromartinc/pyromart`  
**Framework:** PHP (CS-Cart Multi-Vendor)  
**Platform:** pyromart.com / dev.pyromart.com  
**Last Updated:** 2026-07-06  

---

## Overview

Pyromart is a CS-Cart Multi-Vendor e-commerce platform with two API entry points:

1. **Core REST API** (`api.php`) — Standard CS-Cart RESTful API for store management
2. **Smart App API** (`sapi.php`) — Mobile application API for CustomerApp, VendorApp, and mobile-POS

## Authentication

### Core API (`api.php`)
- **Method:** HTTP Basic Auth
- **Credentials:** `username:api_key`
- **API Key:** Generated from CS-Cart admin panel

### Smart App API (`sapi.php`)
- **Method:** Token-based (Bearer token) or Basic Auth
- **Credentials:** `vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0` (dev)
- **Note:** Smart App API uses `SMART_APP` constant for area definition

## Base URLs

```
https://dev.pyromart.com/api.php?_d=<entity>     (Core API)
https://dev.pyromart.com/sapi.php?_d=<entity>     (Smart App API)
```

## API Pattern

CS-Cart uses a REST-like pattern where each entity class extends `AEntity`:

| HTTP Method | Class Method | Action |
|-------------|-------------|--------|
| GET (list) | `index()` | List entities |
| GET (id) | `index($id)` | Get single entity |
| POST | `create()` | Create entity |
| PUT | `update($id)` | Update entity |
| DELETE | `delete($id)` | Delete entity |

---

## Core REST API Entities (24)

Accessed via: `api.php?_d=<entity_name>`

| Entity | Path | Methods | Description |
|--------|------|---------|-------------|
| Auth | `/auth` | POST | Authentication |
| AuthTokens | `/auth_tokens` | GET, POST, DELETE | API token management |
| Blocks | `/blocks` | GET | CMS layout blocks |
| Carts | `/carts` | GET, POST, PUT, DELETE | Shopping cart management |
| Categories | `/categories` | GET, POST, PUT, DELETE | Product categories |
| Exceptions | `/exceptions` | — | Error handling |
| Features | `/features` | GET, POST, PUT, DELETE | Product features/attributes |
| Languages | `/languages` | GET | Available languages |
| Langvars | `/langvars` | GET | Language variables |
| Options | `/options` | GET, POST, PUT, DELETE | Product options/variants |
| Orders | `/orders` | GET, POST, PUT | Order management |
| Pages | `/pages` | GET, POST, PUT, DELETE | CMS pages |
| Payments | `/payments` | GET, POST, PUT, DELETE | Payment methods |
| Products | `/products` | GET, POST, PUT, DELETE | Product catalog CRUD |
| Settings | `/settings` | GET, PUT | Store configuration |
| Shipments | `/shipments` | GET, POST, PUT | Shipment tracking |
| Shippings | `/shippings` | GET, POST, PUT, DELETE | Shipping methods |
| Statuses | `/statuses` | GET | Order/product statuses |
| Stores | `/stores` | GET | Store/vendor listing |
| Taxes | `/taxes` | GET, POST, PUT, DELETE | Tax configuration |
| Usergroups | `/usergroups` | GET, POST, PUT, DELETE | User group management |
| Users | `/users` | GET, POST, PUT, DELETE | User account management |
| Vendors | `/vendors` | GET | Vendor listing |
| Warehouses | `/warehouses` | GET, POST, PUT, DELETE | Warehouse management |

### Versioned API Entities

**v10 (legacy, 15 entities):**
Categories, Features, Languages, Langvars, Orders, Payments, Products, Settings, Shipments, Shippings, Statuses, Stores, Taxes, Users, Vendors

**v20 (2 entities):**
Products, Users

---

## Smart App API Entities (78)

Accessed via: `sapi.php?_d=<entity_name>`

### Smart App (Legacy) — 45 Entities

| Entity | Description |
|--------|-------------|
| AddNotificationUsersApi | Register notification users |
| Addofflinecart | Add items to offline cart |
| Addtocart | Add items to cart |
| Addtowishlist | Add items to wishlist |
| CategoriesApi | Category listing/management |
| CodAvailability | Check COD availability |
| Comparison | Product comparison |
| Coupon | Coupon management |
| DynamicHomepage | Dynamic homepage content |
| EcContactVendor | Contact vendor |
| EcPaymentNotification | Payment notifications |
| EcProfilefields | Profile field management |
| EcRma | RMA/return management |
| ExtendedDiscussion | Extended discussion/reviews |
| ExtendedVendors | Extended vendor info |
| Extendedcategories | Extended category info |
| Extendedcheckout | Extended checkout process |
| Extendedorders | Extended order management |
| Extendedproducts | Extended product info |
| Extendedusers | Extended user management |
| Features | Product features |
| Filters | Product filters |
| GetSearchSuggestion | Search suggestions |
| Getwishlistproduct | Get wishlist products |
| Homepage | Homepage content |
| HomepageApi | Homepage API |
| HomepageProducts | Homepage featured products |
| IosDeviceToken | iOS push notification token |
| Login | User login |
| MultipleProfiles | Multiple profile management |
| Notification | Notification management |
| OrderTracker | Order tracking |
| ProductFeatures | Product feature management |
| Promocode | Promo code management |
| Promotions | Promotions/discounts |
| SetLanguage | Set app language |
| SmartAppChat | In-app chat |
| Sociallogin | Social media login |
| Subscribe | Newsletter subscription |
| VendorLandingPage | Vendor landing page |
| VendorStores | Vendor store listing |
| Vendors | Vendor management |
| VendorsPage | Vendor page content |
| Viewcart | View cart contents |

### EC Smart App (Current) — 33 Entities

| Entity | Description |
|--------|-------------|
| AddressesApi | Address management |
| AuctionApi | Product auction management |
| CartApi | Shopping cart operations |
| CategoryListApi | Category list for mobile |
| CheckoutApi | Checkout process |
| EcGeofenceApi | Geofence for location-based vendors |
| EcUploadFile | File upload |
| ExtProductsApi | Extended product listing |
| FiltersApi | Product filters |
| GiftCertificateApi | Gift certificate management |
| HomepageApi | Homepage content |
| LanguagesApi | Language selection |
| LoginApi | User authentication |
| OrderDetailApi | Order details |
| OrderHistoryApi | Order history |
| PagesApi | CMS pages |
| ProductListingApi | Product listing for mobile |
| ProductsApi | Product CRUD |
| ProfilesApi | User profile management |
| ReviewsApi | Product reviews |
| RewardPointsApi | Reward points system |
| RmaApi | Return/merchandise authorization |
| ScanQrCodeApi | QR code scanning |
| SearchApi | Product search |
| SignupApi | User registration |
| SocialLoginApi | Social media login |
| UploadPrescriptionApi | Prescription upload |
| VendorApi | Vendor management |
| VendorCommunicationApi | Vendor-buyer messaging |
| VendorsApi | Vendor listing |
| VendorsProductGrid | Vendor product grid |
| WishlistApi | Wishlist management |

---

## Mobile App API Consumption

The mobile apps consume the Smart App API:

### CustomerApp
**Base URL:** `https://dev.pyromart.com/sapi.php?_d=`

| API Constant | Entity | Purpose |
|--------------|--------|---------|
| LOGIN_API | LoginApi | User login |
| SIGNUP_API | SignupApi | User registration |
| HOME_PAGE_API | HomepageApi | Homepage |
| ORDER_LIST_API | OrderListApi | Order list |
| ORDER_DETAIL_API | OrderDetailApi | Order details |
| ORDER_HISTORY_API | OrderHistoryApi | Order history |
| PRODUCT_LIST_API | ProductsApi | Product listing |
| WISHLIST_API | WishlistApi | Wishlist |
| REVIEWS_API | ReviewsApi | Reviews |
| CATEGORY_LIST_API | CategoryListApi | Categories |
| SEARCH_API | SearchApi | Search |
| CART_API | CartApi | Cart |
| PROFILE_API | ProfilesApi | User profile |
| ADDRESSES_API | AddressesApi | Addresses |
| CHECKOUT_API | CheckoutApi | Checkout |
| FILTERS_API | FiltersApi | Product filters |
| VENDOR_COMMUNICATION_API | VendorCommunicationApi | Vendor messaging |
| OTP_LOGIN_API | OtpLoginApi | OTP login |
| WALLET_API | WalletApi | Wallet |
| REWARD_POINTS_API | RewardPointsApi | Reward points |
| SCAN_QR_CODE_API | ScanQrCodeApi | QR scanning |
| VENDOR_API | VendorApi | Vendor info |
| AUCTION_API | AuctionApi | Auctions |
| VENDORS_PRODUCT_GRID | VendorsProductGrid | Vendor products |
| GEOFENCE_API | EcGeofenceApi | Geofence |
| VENDORS_API | VendorsApi | Vendors list |
| PAGES_API | Pages | CMS pages |

### VendorApp
**Base URL:** `https://dev.pyromart.com/api/`

| API Constant | Entity | Purpose |
|--------------|--------|---------|
| REGISTER_USER | `/user/registerUser` | User registration |
| LOGIN_USER | `VnLoginApi` | Vendor login |
| FORGOT_PASSWORD | `VnLoginApi/99` | Password reset |
| PRODUCTS_API | `VnProductsApi` | Product management |
| ORDERS_LIST_API | `VnOrdersListApi` | Orders list |
| OREDER_API | `VnOrderApi` | Single order |
| START_API | `VnStartApi` | App initialization |
| DASHBOARD_API | `VnDashboardApi` | Dashboard data |
| COMMUNICAION_API | `VnCommunicationApi` | Communication |
| PROFILE_API | `VnProfileApi` | Profile management |
| COAMPANY_PROFILE_API | `VnCompanyApi` | Company profile |
| SIGNUP_API | `VnSignupApi` | Signup |
| PRODUCT_API | `VnProductApi` | Single product |
| CATEGORY_API | `VnCategoriesApi` | Categories |
| UPLOAD_IMAGE | `VnUploadFile` | File upload |
| OTP_LOGIN_API | `VnOtpLoginApi` | OTP login |
| PRODUCT_OPTIONS_API | `VnProductOption` | Product options |

---

## Payment Integrations

The `app/payments/` directory contains 40+ payment processor integrations:

| File | Payment Processor |
|------|------------------|
| `pay_read.php` | Generic payment redirect |
| `alpha_bank.php` | Alpha Bank |
| `cresecure.php` | CRE Secure |
| `eway_rapidapi_direct.php` | eWay Rapid API |
| `skrill_ewallet.php` | Skrill eWallet |
| `thaiepay.php` | Thai ePay |
| `totalwebpp.php` | TotalWeb |
| `worldpay.php` | Worldpay |

These are payment **redirect handlers**, not API endpoints. They receive callback data from payment processors.

---

## Additional Endpoints (from controllers)

CS-Cart also exposes endpoints via the dispatch system:
- `index.php?dispatch=<controller>.<mode>`

Controllers found in `app/controllers/`:
- Frontend: auth, products, categories, orders, checkout, pages, search, sitemap, promotions, companies, profiles
- Backend: same set + admin panel controllers
- Common: notifications, payment_notification, image, debugger, helpdesk_connector

---

## What Still Needs Deep Analysis

1. **Each Smart API entity** — read every PHP file in `smart_app` and `ec_smart_app` entities to document:
   - Exact HTTP methods supported
   - Request parameters
   - Response schemas
   - Auth requirements per endpoint
2. **Payment processor endpoints** — document each payment handler's callback structure
3. **Controller dispatch routes** — map all `index.php?dispatch=X.Y` routes
4. **Webhook endpoints** — Clover webhook file found, needs investigation
5. **Remaining repos** — web-POS, tab-POS, DillPixelPOS, mobile, Pyromart-Products, devops