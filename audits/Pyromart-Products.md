# Pyromart-Products — API Endpoint Audit

## Overview
- **Repo:** pyromartinc/Pyromart-Products
- **Stack:** Django 4.x + Django REST Framework (Python)
- **Auth:** No explicit auth on API endpoints (no authentication classes specified on APIView); Django admin requires session auth
- **Scanned:** 2026-07-07

## Endpoints

### [GET] /
- **Purpose:** Index page rendering the latest 5 products in an HTML template (`products/index.html`)
- **Auth:** None
- **Params:** None
- **Response:** HTML page with product list

### [POST] /admin/firework/product/import_csv
- **Purpose:** Upload a pipe-delimited CSV file to bulk-import products. Parses brand, category, product name, case, packing, barcode, pack barcode, SKU, image link, YouTube link, description, shots, duration, CBM, and weight. Syncs brand/category, creates product, then spawns a background thread to download/resize/upload product images to S3.
- **Auth:** Django admin session (admin site URL)
- **Params:** Multipart form data — `pyr_product_file` (file upload)
- **Response:** Redirect to `/admin/firework/product` with info message: "There are {N} new products were inserted."
- **Notes:** CSV delimiter is `|` (pipe), first row is header. Threaded image processing uses `urllib.request.urlretrieve` to download images, resizes locally, uploads to S3, then cleans up local files.

### [GET] /admin/firework/product/export_csv
- **Purpose:** Export the 5 most recently created products as a CSV file download
- **Auth:** Django admin session (admin site URL)
- **Params:** None
- **Response:** CSV file attachment (timestamped filename), columns: Brand, Category, Product Name, Case, Packing, Barcodes, Pack Barcode, SKU, Image Link, Youtube Link, Description, Shots, Duration, CBM, Weight
- **Notes:** Hardcoded limit of 5 products (`[:5]`). No filtering or pagination.

### [GET] /api/products/
- **Purpose:** List products with filtering and pagination (REST API)
- **Auth:** None (no auth class on APIView)
- **Params:**
  - `product_name` (query, optional) — filter by product name (contains lookup)
  - `brand_id` (query, optional) — filter by brand FK
  - `category_id` (query, optional) — filter by category FK
  - `page` (query, optional, default=1) — page number, 25 items per page
- **Response:** JSON array of serialized product objects with fields: `id`, `product_name`, `slug`, `description`, `case`, `packing`, `barcode`, `pack_barcode`, `sku`, `image_link`, `youtube_link`, `shots`, `duration`, `cbm`, `weight`, `brand` (brand_name string), `category` (category_name string), `created_at`, `updated_at`
- **Notes:** Excludes products with null/empty image_link (line: `products.exclude(image_link__isnull=False).exclude(image_link__exact='')`). Ordered by `-created_at`.

### [GET] /api/brands/
- **Purpose:** List all brands with non-null, non-empty brand names
- **Auth:** None
- **Params:** None
- **Response:** JSON array of `{ id, brand_name }`
- **Notes:** Excludes null and empty-string brand names.

### [GET] /api/categories/
- **Purpose:** List all categories with non-null, non-empty category names
- **Auth:** None
- **Params:** None
- **Response:** JSON array of `{ id, category_name }`
- **Notes:** Excludes null and empty-string category names.

## Notes

- **URL routing:** Root URL config (`pyromart/urls.py`) includes `firework.urls` at `''` and Django admin at `/admin/`.
- **Database tables:** Products use `pyr_product`, brands use `pyr_brand`, categories use `pyr_category` (custom `db_table` names, not Django defaults).
- **No CORS configuration visible** — API endpoints may not be accessible from browser-based clients without additional setup.
- **No authentication on REST API endpoints** — `/api/products/`, `/api/brands/`, `/api/categories/` are publicly readable.
- **CSV import uses `|` (pipe) delimiter**, not comma — unusual for a CSV endpoint.
- **Image processing is threaded** — `process_images` runs in a separate thread after product creation, downloading from external URLs, resizing, uploading to S3, and cleaning up local copies.
- **Serializers** are defined in `firework/serializers.py` using DRF `ModelSerializer`.
- **The `upload` view in `views.py`** is dead code (guarded by `False` condition) — superseded by `controllers/products.py:import_csv`.