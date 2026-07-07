# VendorApp — Repository Audit

## Overview
- **Repo:** pyromartinc/VendorApp
- **Size:** 94 MB
- **Created:** 2022-05-06
- **Description:** React Native Vendor Mobile App
- **API Endpoints:** 0 (consumer only)
- **Framework:** React Native (JavaScript)

## Findings

Vendor-facing mobile application for the pyromart platform. Consumes the core API (api/) with Vn* prefixed entities.

### Configuration
- **Base URL:** `https://dev.pyromart.com/api/`
- **Auth:** Basic Auth (`vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`)
- **API Pattern:** Direct entity name (e.g., `VnLoginApi`)

### Consumed Endpoints (17 entities)
| Entity | Purpose |
|--------|--------|
| VnLoginApi | Vendor login (POST) |
| VnSignupApi | Vendor signup |
| VnOtpLoginApi | OTP login (POST) |
| VnStartApi | App initialization |
| VnDashboardApi | Dashboard data |
| VnProductsApi | Product management |
| VnProductApi | Single product |
| VnProductOption | Product options |
| VnCategoriesApi | Categories |
| VnOrdersListApi | Orders list |
| VnOrderApi | Single order |
| VnCommunicationApi | Messaging |
| VnProfileApi | Profile management |
| VnCompanyApi | Company profile |
| VnUploadFile | File upload |
| /user/registerUser | User registration |

### API Constants (from `src/api/ApiConstants.js`)
All endpoints defined as constants with HTTP methods specified.

## Security
⚠️ Hardcoded API credentials in `src/api/ApiConstants.js`

## Verdict
No own API endpoints. Documented as a core API consumer.
