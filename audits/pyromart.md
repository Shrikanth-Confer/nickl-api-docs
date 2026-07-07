# pyromart — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/pyromart
- **Stack:** PHP / CS-Cart Multi-Vendor v4.12.2.SP1 (Twig-based templating, MySQL backend)
- **Auth:** HTTP Basic Auth (API key + user) or Bearer token (auth token via `/api/auth_tokens`). Customer token auth supported via storefront REST API. Admin/vendor API requires API key credentials. GraphQL API inherits the same auth.
- **Scanned:** 2026-07-07

## Architecture

The platform exposes **three distinct API surfaces**, all routed through `.htaccess` rewrite rules:

1. **Core REST API** (`api.php`) — CS-Cart's built-in REST API at `/api/`. Entities live in `app/Tygh/Api/Entities/`. Versioned (v1.0, v2.0, v2.1 current). HTTP method maps to CRUD: GET→`index`, POST→`create`, PUT→`update`, DELETE→`delete`.

2. **Smart App API** (`sapi.php`) — Custom mobile app API at `/sapi/`. Entities live in `app/addons/ec_smart_app/Tygh/Api/Entities/`. Uses the same `AEntity` base class but routes through `SmartApi` instead of `Api`. Supports `lang_code` query param override.

3. **Storefront REST API** (`/api/` with SRA entities) — Customer-facing REST endpoints via `app/addons/storefront_rest_api/Tygh/Api/Entities/v40/`. These are registered as addon-based entity overrides on the core API.

4. **GraphQL API** (`/api/graphql`) — Exposed via `app/addons/graphql_api/`. A single endpoint handles all GraphQL queries and mutations.

### URL Routing (from `.htaccess`)
```
RewriteCond %{REQUEST_URI} ^api/(.*)$ [or]
RewriteCond %{REQUEST_URI} .*/api/(.*)$
RewriteRule .*api/(.*)$ api.php?_d=$1 [L,QSA]
```
All API requests go through `api.php?_d=<resource_path>`. The `Api` class parses `_d` to determine entity name, ID, and child entities.

### Authentication
- **API Key Auth:** HTTP Basic with `user` + `api_key` (32-char hex). Looked up via `fn_get_api_user()`.
- **Token Auth:** Bearer token obtained via `POST /api/auth_tokens`. Token tied to user ID with TTL.
- **Customer Access:** When `api_allow_customer` tweak is enabled, customer-level access is granted with `privilegesCustomer()` checks.
- **Admin Backdoor:** `admin.php` has a hidden `let_me_2332jsd` parameter that auto-logs in as any user_id — **critical security issue**.

---

## Endpoints

### 1. Core REST API (`/api/`)

All endpoints below are accessible at `https://<domain>/api/<resource>` with appropriate HTTP method.

---

### GET /api/products
- **Purpose:** List products or get a single product
- **Auth:** API key (admin/vendor: `view_catalog`; customer: `true`)
- **Params:**
  - Path: optional `id` — `/api/products/{id}` for single product
  - Query: `items_per_page`, `lang_code`, `get_options`, `get_features`, `get_detailed`, `get_icon`, `get_additional`, `category_ids`, `cid`, `price_from`, `price_to`, `extend`, `selected_options`, etc.
- **Response:** Single: product object with features, images, options. List: `{ products: [...], params: { search... } }`
- **Child entities:** `features`, `discussions` — e.g., `/api/products/{id}/features`

### POST /api/products
- **Purpose:** Create a product
- **Auth:** API key with `manage_catalog` privilege
- **Params (body):** `category_ids` (required, array or comma-separated), `price` (required), `product_features`, `main_pair` (image), `image_pairs`, `product`, `status`, etc.
- **Response:** `201` → `{ product_id: int }`

### PUT /api/products/{id}
- **Purpose:** Update a product
- **Auth:** API key with `manage_catalog` privilege
- **Params (body):** Same as create, plus `product_id` is ignored
- **Response:** `200` → `{ product_id: int }`

### DELETE /api/products/{id}
- **Purpose:** Delete a product
- **Auth:** API key with `manage_catalog` privilege
- **Response:** `204` (no content)

---

### GET /api/orders
- **Purpose:** List orders or get a single order
- **Auth:** API key (admin/vendor: `view_orders`; customer token: own orders only)
- **Params:**
  - Path: optional `id` — `/api/orders/{id}`
  - Query: `items_per_page`, `user_id`, `status`, `get_orders_data`, `currency`
- **Response:** Single: full order detail (sans `processor_params`). List: `{ orders: [...], params: {...} }`

### POST /api/orders
- **Purpose:** Create/place an order
- **Auth:** API key with `create_order` privilege, or customer token auth
- **Params (body):** `user_id` or `user_data` (required), `payment_id` (required), `shipping_id` or `shipping_ids` (required), `products` (required, array of `{ product_id, amount, ... }`), `coupon_codes`, `action` (`save`|`place`), `currency`
- **Response:** `201` → `{ order_id, order_data, suborder_ids?, suborders_data? }` (Multi-Vendor splits orders)

### PUT /api/orders/{id}
- **Purpose:** Update an order (full recalculation or status-only update)
- **Auth:** API key with `edit_order` privilege
- **Params (body):** `status` (for status-only update), `products`, `shipping_ids`, `payment_id`, `user_id`, `user_data`, `notify_user`, `notify_department`, `notify_vendor`
- **Response:** `200` → `{ order_id: int }`

### DELETE /api/orders/{id}
- **Purpose:** Delete an order
- **Auth:** API key with `delete_orders` privilege
- **Response:** `204` (no content)

---

### GET /api/categories
- **Purpose:** List categories or get single category
- **Auth:** API key (`view_catalog`); customer: `true`
- **Params:** Path `id`, `items_per_page`, `lang_code`, `parent_category_id`
- **Response:** Single category object or `{ categories: [...], params: {...} }`

### POST /api/categories
- **Purpose:** Create a category
- **Auth:** `manage_catalog`
- **Params (body):** `category`, `parent_id`, `status`, etc.
- **Response:** `201` → `{ category_id: int }`

### PUT /api/categories/{id}
- **Purpose:** Update a category
- **Auth:** `manage_catalog`
- **Response:** `200` → `{ category_id: int }`

### DELETE /api/categories/{id}
- **Purpose:** Delete a category
- **Auth:** `manage_catalog`
- **Response:** `204`

---

### GET /api/users
- **Purpose:** List users or get single user
- **Auth:** API key (`view_users`)
- **Params:** `id`, `items_per_page`, `user_type`, `status`
- **Response:** User object or `{ users: [...], params: {...} }`

### POST /api/users
- **Purpose:** Create a user
- **Auth:** `manage_users`
- **Params (body):** `email`, `password`, `user_type`, `company_id`, etc.
- **Response:** `201` → `{ user_id: int }`

### PUT /api/users/{id}
- **Purpose:** Update a user
- **Auth:** `manage_users`
- **Response:** `200` → `{ user_id: int }`

### DELETE /api/users/{id}
- **Purpose:** Delete a user
- **Auth:** `manage_users`
- **Response:** `204`

---

### POST /api/auth_tokens
- **Purpose:** Obtain an auth token for API access (login)
- **Auth:** None (public endpoint)
- **Params (body):** `email` (required), `password` (required)
- **Response:** `201` → `{ token: string, ttl: int }` (TTL in seconds)

---

### POST /api/auth
- **Purpose:** Password recovery / generate login key
- **Auth:** `manage_users` (admin); not available to customers
- **Params (body):** `email` (required), `notify` (bool), `redirect_url` (optional)
- **Response:** `201` → If `notify=true`: `{ message: "instructions sent" }`. If `notify=false`: `{ key: string, link: string }`

---

### GET /api/carts
- **Purpose:** List user carts or get a specific user's cart
- **Auth:** `view_users` (admin); `manage_users` for delete
- **Params:** `id` (user_id), `items_per_page`, `company_id`
- **Response:** Single: cart with products. List: `{ carts: [...], params: {...} }`

### DELETE /api/carts/{user_id}
- **Purpose:** Delete a user's cart
- **Auth:** `manage_users`
- **Response:** `204`

---

### GET /api/shippings
- **Purpose:** List shipping methods
- **Auth:** API key
- **Params:** `id`, `items_per_page`
- **Response:** Shipping object or `{ shippings: [...], params: {...} }`

### POST /api/shippings
- **Purpose:** Create shipping method
- **Auth:** `manage_shippings`
- **Response:** `201` → `{ shipping_id: int }`

### PUT /api/shippings/{id}
- **Purpose:** Update shipping method
- **Auth:** `manage_shippings`
- **Response:** `200`

### DELETE /api/shippings/{id}
- **Purpose:** Delete shipping method
- **Auth:** `manage_shippings`
- **Response:** `204`

---

### GET /api/payments
- **Purpose:** List payment methods
- **Auth:** API key
- **Params:** `id`, `items_per_page`
- **Response:** Payment method object or `{ payments: [...], params: {...} }`

### POST /api/payments
- **Purpose:** Create payment method
- **Auth:** `manage_payments`
- **Response:** `201` → `{ payment_id: int }`

### PUT /api/payments/{id}
- **Purpose:** Update payment method
- **Auth:** `manage_payments`
- **Response:** `200`

### DELETE /api/payments/{id}
- **Purpose:** Delete payment method
- **Auth:** `manage_payments`
- **Response:** `204`

---

### GET /api/shipments
- **Purpose:** List shipments or get single shipment
- **Auth:** API key
- **Params:** `id`, `items_per_page`, `order_id`
- **Response:** Shipment object or `{ shipments: [...], params: {...} }`

### POST /api/shipments
- **Purpose:** Create shipment
- **Auth:** `manage_shippings` / `edit_orders`
- **Params (body):** `order_id`, `shipping_id`, `carrier`, `tracking_number`, `products`
- **Response:** `201` → `{ shipment_id: int }`

### PUT /api/shipments/{id}
- **Purpose:** Update shipment
- **Auth:** `manage_shippings`
- **Response:** `200`

### DELETE /api/shipments/{id}
- **Purpose:** Delete shipment
- **Auth:** `manage_shippings`
- **Response:** `204`

---

### GET /api/settings
- **Purpose:** List settings or get single setting
- **Auth:** API key
- **Params:** `id`, `section`, `subsection`, `items_per_page`
- **Response:** Setting object or `{ settings: [...], params: {...} }`

### POST /api/settings
- **Purpose:** Create/update setting
- **Auth:** `manage_settings`
- **Response:** `201`

### PUT /api/settings/{id}
- **Purpose:** Update setting
- **Auth:** `manage_settings`
- **Response:** `200`

### DELETE /api/settings/{id}
- **Purpose:** Delete setting
- **Auth:** `manage_settings`
- **Response:** `204`

---

### GET /api/stores
- **Purpose:** List stores (vendor storefronts)
- **Auth:** API key
- **Params:** `id`, `items_per_page`
- **Response:** Store object or `{ stores: [...], params: {...} }`

### GET /api/vendors
- **Purpose:** List vendors (extends Stores entity)
- **Auth:** API key
- **Response:** Vendor list with vendor-specific data

---

### GET /api/usergroups
- **Purpose:** List user groups
- **Auth:** API key
- **Params:** `id`, `with_privileges`
- **Response:** Usergroup object or list

### POST /api/usergroups
- **Purpose:** Create user group
- **Auth:** `manage_usergroups`
- **Response:** `201`

### PUT /api/usergroups/{id}
- **Purpose:** Update user group
- **Auth:** `manage_usergroups`

### DELETE /api/usergroups/{id}
- **Purpose:** Delete user group
- **Auth:** `manage_usergroups`

---

### GET /api/languages
- **Purpose:** List languages
- **Auth:** API key
- **Response:** Language object or list

### POST /api/languages
- **Purpose:** Create language
- **Auth:** `manage_languages`

### PUT /api/languages/{id}
- **Purpose:** Update language
- **Auth:** `manage_languages`

### DELETE /api/languages/{id}
- **Purpose:** Delete language
- **Auth:** `manage_languages`

---

### GET /api/statuses
- **Purpose:** List order/shipment statuses
- **Auth:** API key
- **Params:** `type` (O=order, S=shipment)
- **Response:** Status object or list

### POST /api/statuses
- **Purpose:** Create status
- **Auth:** `manage_orders`

### PUT /api/statuses/{id}
- **Purpose:** Update status
- **Auth:** `manage_orders`

### DELETE /api/statuses/{id}
- **Purpose:** Delete status
- **Auth:** `manage_orders`

---

### GET /api/taxes
- **Purpose:** List taxes
- **Auth:** API key
- **Response:** Tax object or list

### POST /api/taxes
- **Purpose:** Create tax
- **Auth:** `manage_taxes`

### PUT /api/taxes/{id}
- **Purpose:** Update tax
- **Auth:** `manage_taxes`

### DELETE /api/taxes/{id}
- **Purpose:** Delete tax
- **Auth:** `manage_taxes`

---

### GET /api/pages
- **Purpose:** List CMS pages
- **Auth:** API key
- **Params:** `id`, `items_per_page`, `parent_id`
- **Response:** Page object or list

### POST /api/pages
- **Purpose:** Create CMS page
- **Auth:** `manage_pages`

### PUT /api/pages/{id}
- **Purpose:** Update CMS page
- **Auth:** `manage_pages`

### DELETE /api/pages/{id}
- **Purpose:** Delete CMS page
- **Auth:** `manage_pages`

---

### GET /api/features
- **Purpose:** List product features
- **Auth:** API key
- **Response:** Feature object or list

### POST /api/features
- **Purpose:** Create product feature
- **Auth:** `manage_catalog`

### PUT /api/features/{id}
- **Purpose:** Update product feature
- **Auth:** `manage_catalog`

### DELETE /api/features/{id}
- **Purpose:** Delete product feature
- **Auth:** `manage_catalog`

---

### GET /api/blocks
- **Purpose:** List content blocks
- **Auth:** API key
- **Response:** Block object or list

### POST /api/blocks
- **Purpose:** Create block
- **Auth:** `manage_blocks`

### PUT /api/blocks/{id}
- **Purpose:** Update block
- **Auth:** `manage_blocks`

### DELETE /api/blocks/{id}
- **Purpose:** Delete block
- **Auth:** `manage_blocks`

---

### GET /api/langvars
- **Purpose:** List language variables
- **Auth:** API key
- **Params:** `lang_code`, `items_per_page`
- **Response:** Language variable object or list

### POST /api/langvars
- **Purpose:** Create language variable
- **Auth:** `manage_languages`

### PUT /api/langvars/{id}
- **Purpose:** Update language variable
- **Auth:** `manage_languages`

### DELETE /api/langvars/{id}
- **Purpose:** Delete language variable
- **Auth:** `manage_languages`

---

### GET /api/warehouses
- **Purpose:** List warehouses for a vendor (child entity of vendors)
- **Auth:** API key (any)
- **Params:** `id` (warehouse_id), parent vendor context
- **Response:** `{ warehouses: [...] }` with product amounts

### POST /api/warehouses
- **Purpose:** Set warehouse product amounts or bin locations
- **Auth:** API key (any — no privilege check)
- **Params (body):** `warehouse_id`, `product_id`, `amount` (for amount update), `bin_and_row` (for bin location update), `usergroup_id`, `piece`, `pack`, `box`, `case` (for pricing matrix)
- **Response:** `200` → `{ success: bool, message?: string }`

---

### GET /api/version
- **Purpose:** Get API version
- **Auth:** None (fake entity)
- **Response:** `{ Version: "2.1" }`

---

### 2. GraphQL API (`/api/graphql`)

### GET/POST /api/graphql
- **Purpose:** Execute GraphQL queries and mutations
- **Auth:** API key or token (privileges depend on operation)
- **Params:**
  - GET: `query` (string), `variables` (JSON)
  - POST: `query`, `variables`, or multipart with `operations` + `map` for file uploads
- **Response:** Standard GraphQL response `{ data: {...}, errors: [...] }`

#### GraphQL Queries (read operations):
| Query | Purpose |
|-------|---------|
| `products` | List products with pagination/filtering |
| `product` | Get single product by ID |
| `categories` | List categories |
| `category` | Get single category |
| `orders` | List orders |
| `order` | Get single order |
| `productFeatures` | List product features |
| `productFeature` | Get single product feature |
| `currencies` | List currencies |
| `currency` | Get single currency |
| `carriers` | List shipping carriers |
| `orderStatuses` | List order statuses |

#### GraphQL Mutations (write operations):
| Mutation | Purpose |
|----------|---------|
| `createProduct` | Create a product |
| `updateProduct` | Update a product |
| `deleteProduct` | Delete a product |
| `updateOrder` | Update an order |

---

### 3. Storefront REST API (SRA — customer-facing, `/api/` with SRA entities)

These entities extend/override the core API for customer token auth access.

### POST /api/sra_auth_tokens
- **Purpose:** Customer login via mobile app
- **Auth:** None (public)
- **Params (body):** `email`, `password`
- **Response:** Auth token + TTL

### GET /api/sra_profile
- **Purpose:** Get current user's profile
- **Auth:** Customer token
- **Response:** Profile data

### POST /api/sra_profile
- **Purpose:** Create/update profile
- **Auth:** Customer token
- **Response:** Updated profile

### PUT /api/sra_profile/{id}
- **Purpose:** Update profile
- **Auth:** Customer token

### DELETE /api/sra_profile/{id}
- **Purpose:** Delete profile
- **Auth:** Customer token

### GET /api/sra_products
- **Purpose:** List products for storefront
- **Auth:** Customer token or public
- **Response:** Products with storefront-specific formatting

### GET /api/sra_categories
- **Purpose:** List categories for storefront
- **Auth:** Customer token or public

### GET /api/sra_pages
- **Purpose:** List CMS pages for storefront
- **Auth:** Customer token or public

### GET /api/sra_cart_content
- **Purpose:** Get current user's cart contents
- **Auth:** Customer token
- **Response:** Cart with products, totals, shipping

### POST /api/sra_cart_content
- **Purpose:** Add/update cart items
- **Auth:** Customer token
- **Params (body):** `product_id`, `amount`, `product_options`

### PUT /api/sra_cart_content/{id}
- **Purpose:** Update cart item
- **Auth:** Customer token

### DELETE /api/sra_cart_content/{id}
- **Purpose:** Remove item from cart
- **Auth:** Customer token

### GET /api/sra_orders
- **Purpose:** List customer's orders
- **Auth:** Customer token (own orders only)

### POST /api/sra_orders
- **Purpose:** Place order from cart
- **Auth:** Customer token

### GET /api/sra_wishlist
- **Purpose:** Get customer's wishlist
- **Auth:** Customer token

### GET /api/sra_currencies
- **Purpose:** List available currencies
- **Auth:** Public

### GET /api/sra_languages
- **Purpose:** List available languages
- **Auth:** Public

### GET /api/sra_profile_fields
- **Purpose:** List profile field definitions
- **Auth:** Customer token

### GET /api/sra_translations
- **Purpose:** Get translation strings for storefront UI
- **Auth:** Public

### GET /api/sra_storefront
- **Purpose:** Get storefront configuration/settings
- **Auth:** Public

### GET /api/sra_discussion
- **Purpose:** Get product/page discussions (reviews/comments)
- **Auth:** Customer token

### POST /api/sra_discussion
- **Purpose:** Add a review/comment
- **Auth:** Customer token

### GET /api/sra_notifications
- **Purpose:** List notifications for customer
- **Auth:** Customer token

### GET /api/sra_settlements
- **Purpose:** List vendor settlements (marketplace)
- **Auth:** Customer token

### GET /api/sra_vendors
- **Purpose:** List vendors for storefront
- **Auth:** Customer token or public

### GET /api/sra_bm_layouts
- **Purpose:** Get block manager layouts
- **Auth:** Customer token

### GET /api/sra_bm_blocks
- **Purpose:** Get block manager blocks
- **Auth:** Customer token

### GET /api/sra_bm_locations
- **Purpose:** Get block manager locations
- **Auth:** Customer token

### POST /api/sra_recover_password
- **Purpose:** Request password recovery
- **Auth:** Public

---

### 4. Smart App API (`/sapi/` — mobile app custom API)

Accessed via `sapi.php`. All entities follow the same `AEntity` pattern. Entity name in URL maps to class name (e.g., `/sapi/login_api` → `LoginApi`).

### POST /sapi/login_api
- **Purpose:** Mobile app login (email/password), password recovery, OTP
- **Auth:** Public
- **Params (body):** `email`, `password`, `forget_password`, `lang_code`, `currency_code`, `device_token`, `device_type`
- **Response:** `{ success, message, data: { token, user_info } }`

### POST /sapi/signup_api
- **Purpose:** Mobile app user registration
- **Auth:** Public
- **Params (body):** `email`, `password`, `first_name`, `last_name`, `phone`, etc.
- **Response:** `{ success, message, data: { user_id } }`

### GET /sapi/products_api
- **Purpose:** Get products for mobile app (custom formatting)
- **Auth:** Token or public
- **Params:** `id`, `page`, `items_per_page`, `lang_code`, `currency_code`, `category_id`, `sort_by`, `sort_order`
- **Response:** Custom product listing with app-specific formatting

### GET /sapi/product_listing_api
- **Purpose:** Paginated product listing with filters
- **Auth:** Token or public
- **Params:** `category_id`, `page`, `items_per_page`, `filters`, `sort_by`, `lang_code`, `currency_code`
- **Response:** Paginated products with filter options

### GET /sapi/ext_products_api
- **Purpose:** Extended product details for mobile app
- **Auth:** Token or public
- **Params:** `id`, `lang_code`, `currency_code`
- **Response:** Detailed product with features, options, images

### GET /sapi/category_list_api
- **Purpose:** Category list for mobile app navigation
- **Auth:** Token or public
- **Params:** `parent_id`, `lang_code`
- **Response:** Category tree

### GET /sapi/cart_api
- **Purpose:** Get cart contents for mobile app
- **Auth:** Token
- **Params:** `lang_code`, `currency_code`
- **Response:** Cart with products, totals, shipping estimates

### POST /sapi/cart_api
- **Purpose:** Add to cart from mobile app
- **Auth:** Token
- **Params (body):** `product_id`, `amount`, `product_options`, `lang_code`, `currency_code`
- **Response:** Updated cart

### PUT /sapi/cart_api/{id}
- **Purpose:** Update cart item quantity
- **Auth:** Token
- **Params (body):** `amount`, `product_options`

### DELETE /sapi/cart_api/{id}
- **Purpose:** Remove item from cart
- **Auth:** Token

### GET /sapi/checkout_api
- **Purpose:** Get checkout summary (shipping methods, payment methods)
- **Auth:** Token
- **Params:** `lang_code`, `currency_code`, `address_data`
- **Response:** Available shipping/payment methods, order totals

### POST /sapi/checkout_api
- **Purpose:** Place order from mobile app
- **Auth:** Token
- **Params (body):** `payment_id`, `shipping_id`, `user_data`, `lang_code`, `currency_code`
- **Response:** `{ success, order_id, order_data }`

### GET /sapi/order_detail_api
- **Purpose:** Get order details for mobile app
- **Auth:** Token
- **Params:** `id` (order_id), `lang_code`, `currency_code`
- **Response:** Full order detail with products, status, shipping

### GET /sapi/order_history_api
- **Purpose:** Get order history list for mobile app
- **Auth:** Token
- **Params:** `page`, `items_per_page`, `lang_code`, `currency_code`, `status`
- **Response:** Paginated order list

### GET /sapi/profiles_api
- **Purpose:** Get user profile for mobile app
- **Auth:** Token
- **Params:** `lang_code`
- **Response:** User profile data

### POST /sapi/profiles_api
- **Purpose:** Update user profile from mobile app
- **Auth:** Token
- **Params (body):** `first_name`, `last_name`, `phone`, `email`, etc.
- **Response:** Updated profile

### GET /sapi/addresses_api
- **Purpose:** List saved addresses for mobile app
- **Auth:** Token
- **Response:** Address list

### POST /sapi/addresses_api
- **Purpose:** Add new address
- **Auth:** Token
- **Params (body):** `address`, `city`, `state`, `zipcode`, `country`, `phone`
- **Response:** `{ address_id }`

### PUT /sapi/addresses_api/{id}
- **Purpose:** Update address
- **Auth:** Token

### DELETE /sapi/addresses_api/{id}
- **Purpose:** Delete address
- **Auth:** Token

### GET /sapi/wishlist_api
- **Purpose:** Get wishlist for mobile app
- **Auth:** Token
- **Response:** Wishlist products

### POST /sapi/wishlist_api
- **Purpose:** Add product to wishlist
- **Auth:** Token
- **Params (body):** `product_id`

### DELETE /sapi/wishlist_api/{id}
- **Purpose:** Remove product from wishlist
- **Auth:** Token

### GET /sapi/search_api
- **Purpose:** Search products from mobile app
- **Auth:** Token or public
- **Params:** `q` (search query), `page`, `items_per_page`, `lang_code`, `currency_code`
- **Response:** Search results with products

### GET /sapi/filters_api
- **Purpose:** Get available product filters for a category
- **Auth:** Token or public
- **Params:** `category_id`, `lang_code`
- **Response:** Filter definitions (price range, features, etc.)

### GET /sapi/homepage_api
- **Purpose:** Get homepage content for mobile app (banners, featured products, categories)
- **Auth:** Token or public
- **Params:** `lang_code`, `currency_code`
- **Response:** Banners, product grids, category blocks

### GET /sapi/pages_api
- **Purpose:** Get CMS pages for mobile app (about us, privacy, etc.)
- **Auth:** Token or public
- **Params:** `id`, `lang_code`
- **Response:** Page content

### GET /sapi/languages_api
- **Purpose:** List available languages for mobile app
- **Auth:** Public
- **Response:** Language list

### GET /sapi/vendors_api
- **Purpose:** List vendors for mobile app
- **Auth:** Token or public
- **Params:** `page`, `items_per_page`, `lang_code`
- **Response:** Vendor list with ratings, logos

### GET /sapi/vendor_api
- **Purpose:** Get vendor detail page for mobile app
- **Auth:** Token or public
- **Params:** `id` (vendor_id), `lang_code`, `currency_code`
- **Response:** Vendor info, products, ratings

### GET /sapi/vendors_product_grid
- **Purpose:** Get vendor's product grid for mobile app
- **Auth:** Token or public
- **Params:** `vendor_id`, `page`, `items_per_page`, `sort_by`, `lang_code`
- **Response:** Vendor's product listing

### GET /sapi/reviews_api
- **Purpose:** Get product reviews for mobile app
- **Auth:** Token or public
- **Params:** `product_id`, `page`, `items_per_page`, `lang_code`
- **Response:** Reviews with ratings, comments, author info

### POST /sapi/reviews_api
- **Purpose:** Submit a product review from mobile app
- **Auth:** Token
- **Params (body):** `product_id`, `rating`, `title`, `message`, `name`
- **Response:** `{ success, message }`

### GET /sapi/reward_points_api
- **Purpose:** Get user's reward points balance and history
- **Auth:** Token
- **Params:** `lang_code`
- **Response:** Points balance, history

### GET /sapi/rma_api
- **Purpose:** Get RMA (return merchandise authorization) requests
- **Auth:** Token
- **Params:** `order_id`, `lang_code`
- **Response:** RMA requests list

### POST /sapi/rma_api
- **Purpose:** Create RMA request from mobile app
- **Auth:** Token
- **Params (body):** `order_id`, `product_id`, `reason`, `comment`
- **Response:** `{ success, rma_id }`

### GET /sapi/gift_certificate_api
- **Purpose:** Get gift certificate info
- **Auth:** Token or public
- **Params:** `gift_certificate_code`, `lang_code`
- **Response:** Certificate details, balance

### POST /sapi/gift_certificate_api
- **Purpose:** Apply gift certificate to cart
- **Auth:** Token
- **Params (body):** `gift_certificate_code`
- **Response:** Updated cart totals

### POST /sapi/social_login_api
- **Purpose:** Social media login (Google, Facebook, Apple)
- **Auth:** Public
- **Params (body):** `provider`, `token`, `email`, `lang_code`
- **Response:** Auth token + user info

### POST /sapi/scan_qr_code_api
- **Purpose:** Scan QR code to get product info
- **Auth:** Token or public
- **Params (body):** `qr_code`, `lang_code`, `currency_code`
- **Response:** Product details matching QR code

### POST /sapi/upload_prescription_api
- **Purpose:** Upload prescription file from mobile app
- **Auth:** Token
- **Params (body):** `file` (multipart), `order_id`, `comment`
- **Response:** `{ success, file_id }`

### POST /sapi/ec_upload_file
- **Purpose:** General file upload for mobile app
- **Auth:** Token
- **Params (body):** `file` (multipart), `type`
- **Response:** `{ success, file_path }`

### GET /sapi/auction_api
- **Purpose:** Get auction listings for mobile app
- **Auth:** Token or public
- **Params:** `product_id`, `lang_code`
- **Response:** Auction details, bids

### GET /sapi/vendor_communication_api
- **Purpose:** Get vendor-customer communication threads
- **Auth:** Token
- **Params:** `vendor_id`, `page`, `items_per_page`
- **Response:** Communication threads/messages

### POST /sapi/vendor_communication_api
- **Purpose:** Send message to vendor
- **Auth:** Token
- **Params (body):** `vendor_id`, `subject`, `message`, `files`
- **Response:** `{ success, thread_id }`

### GET /sapi/ec_geofence_api
- **Purpose:** Get geofence configuration for service area checking
- **Auth:** Public
- **Params:** `lat`, `lng`, `lang_code`
- **Response:** Service area availability, boundaries

---

### 5. Web Application Entry Points (non-API)

### GET / (index.php)
- **Purpose:** Customer-facing storefront
- **Auth:** Session-based
- **Notes:** Dispatches to CS-Cart controller system via `fn_dispatch()`

### GET /admin.php (or renamed)
- **Purpose:** Admin panel
- **Auth:** Session-based admin login
- **Notes:** Contains hidden backdoor: `?let_me_2332jsd=1&user_id=N` auto-logs in as user N

### GET /vendor.php
- **Purpose:** Vendor dashboard
- **Auth:** Session-based vendor login

### GET /mastermind.php
- **Purpose:** Admin panel (alternate entry, same as admin.php)
- **Auth:** Session-based admin login

### GET /info.php
- **Purpose:** PHP `phpinfo()` diagnostic page
- **Auth:** None — **security issue** (exposes server configuration)

### GET /adminer.php
- **Purpose:** Adminer database management tool (387KB single-file DB admin)
- **Auth:** Database credentials — **security risk** if exposed

### GET /smtp.php
- **Purpose:** SMTP diagnostic/test script
- **Auth:** None — potential info leak

### GET /email.php
- **Purpose:** Email test script
- **Auth:** None — potential abuse vector

### GET /img1.php
- **Purpose:** Unknown (small PHP file, 556 bytes)
- **Auth:** Unknown

---

## Notes

### Security Issues Found

1. **CRITICAL — Admin backdoor in `admin.php`:** The parameter `let_me_2332jsd` with `user_id` allows unauthenticated login as any user. This is a complete authentication bypass.

2. **CRITICAL — `adminer.php` exposed:** Database administration tool is deployed in the web root. Anyone with DB credentials (or via brute force) can access the database directly.

3. **HIGH — `info.php` exposed:** `phpinfo()` reveals server configuration, paths, extensions, and environment variables to attackers.

4. **HIGH — Hardcoded API credentials in `config.php`:** Clover API auth token and merchant ID are hardcoded:
   - `CLOVER_AUTH_TOKEN = "Bearer aac85dbe-5f76-7b9f-74d8-f810d1cc3bd2"`
   - `CLOVER_MERCHANT_ID = "7THBH4R4MYHG1"`

5. **MEDIUM — Diagnostic scripts in web root:** `smtp.php`, `email.php`, `img1.php`, `ashoktest.txt`, `asdasd.html`, `test.txt` — test/debug files should not be in production.

6. **MEDIUM — `store_closed.html` / `lucrative_store_closed.html`:** Large static HTML files in root — not harmful but indicates messy deployment.

7. **MEDIUM — Warehouses API has no real privilege check:** `privileges()` returns `true` for index and create — any authenticated API user can modify warehouse inventory.

8. **LOW — `sapi.php` Smart App API:** Many entities return `privileges()` as `true` for all methods — the privilege model is loose for the mobile app API. Most endpoints are accessible to any authenticated customer.

### Architecture Notes

- The core REST API follows CS-Cart's standard entity pattern: each entity class implements `index()`, `create()`, `update()`, `delete()` mapped to HTTP GET/POST/PUT/DELETE.
- API versioning: path-prefixed version (e.g., `/api/2.0/products`) falls back to v2.1 if entity not found in requested version. Current version is 2.1. SRA entities are in v4.0 namespace.
- The Smart App API (`sapi.php`) is a custom fork by Ecarter that mirrors the core API pattern but with mobile-app-specific formatting (custom response shapes, `lang_code`/`currency_code` params).
- The Storefront REST API (SRA) addon provides customer-accessible endpoints with token auth for mobile/web storefronts.
- GraphQL API addon provides a modern query interface with queries and mutations for products, orders, categories, currencies, and carriers.
- Payment processor files in `app/payments/` are not API endpoints — they are callback/redirect handlers for various payment gateways (Authorize.Net, SagePay, Stripe, etc.).

### Endpoint Count Summary

| API Surface | Entities | Approximate Endpoints |
|-------------|----------|----------------------|
| Core REST API (v2.1) | 18 entities | ~72 (4 CRUD × 18) |
| Core REST API (v1.0) | 14 entities | ~56 (legacy fallback) |
| Storefront REST API (v4.0) | 21 SRA entities | ~60+ |
| Smart App API (sapi.php) | 33 entities | ~100+ |
| GraphQL API | 16 operations | 16 (1 endpoint) |
| **Total** | **~86 entities** | **~300+ endpoints** |