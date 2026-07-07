# mobile-POS — Repository Audit

## Overview
- **Repo:** pyromartinc/mobile-POS
- **Size:** 12 MB
- **Created:** 2022-05-27
- **API Endpoints:** 0 (consumer only)
- **Framework:** React Native + Redux Toolkit (RTK Query)

## Findings

Point-of-sale mobile app consuming the pyromart Smart API.

### Configuration
- **Base URL:** `https://dev.pyromart.com`
- **Auth:** Bearer token (stored in AsyncStorage)
- **API Client:** RTK Query with custom BaseQuery

### API Modules
- `src/api/categories.ts` — Category API
- `src/api/order.ts` — Order API
- `src/api/products.ts` — Product API
- `src/api/meta.ts` — Meta API
- `src/api/BaseQuery.ts` — Custom base query with Bearer auth

## Verdict
No own API endpoints. POS client consuming Smart API.
