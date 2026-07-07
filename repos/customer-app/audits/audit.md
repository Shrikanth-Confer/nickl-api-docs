# CustomerApp — Repository Audit

## Overview
- **Repo:** pyromartinc/CustomerApp
- **Size:** 114 MB
- **Created:** 2022-04-12
- **Description:** React Native Customer Mobile App
- **API Endpoints:** 0 (consumer only)
- **Framework:** React Native (JavaScript)

## Findings

Consumer-facing mobile application for the pyromart platform. Consumes the Smart App API (sapi.php).

### Configuration
- **Base URL:** `https://dev.pyromart.com`
- **API Pattern:** `sapi.php?_d=<entity>`
- **Auth:** Basic Auth (hardcoded: `vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`)
- **Default Language:** en
- **Default Currency:** USD

### Consumed Endpoints (28 entities)
| Entity | Purpose |
|--------|--------|
| LoginApi | User login |
| SignupApi | User registration |
| OtpLoginApi | OTP-based login |
| SocialLoginApi | Social media login |
| HomepageApi | Homepage content |
| ProductsApi | Product listing |
| CategoryListApi | Category listing |
| SearchApi | Product search |
| CartApi | Shopping cart |
| CheckoutApi | Checkout process |
| OrderListApi | Order list |
| OrderDetailApi | Order details |
| OrderHistoryApi | Order history |
| WishlistApi | Wishlist |
| ReviewsApi | Product reviews |
| ProfilesApi | User profile |
| AddressesApi | Address management |
| FiltersApi | Product filters |
| VendorCommunicationApi | Vendor messaging |
| VendorApi | Vendor details |
| VendorsApi | Vendor listing |
| VendorsProductGrid | Vendor product grid |
| WalletApi | Wallet operations |
| RewardPointsApi | Reward points |
| ScanQrCodeApi | QR code scanning |
| AuctionApi | Auction listings |
| EcGeofenceApi | Geofence checking |
| PagesApi | CMS pages |

### App Features (from config)
- OTP login enabled
- Vendor location visible
- Home search button visible
- Google API key placeholder (needs configuration)

## Security
⚠️ Hardcoded API credentials in `src/config/config.js`

## Verdict
No own API endpoints. Documented as a Smart API consumer.
