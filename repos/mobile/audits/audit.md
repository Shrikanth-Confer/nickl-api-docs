# mobile — Repository Audit

## Overview
- **Repo:** pyromartinc/mobile
- **Size:** 5.4 MB
- **Created:** 2022-05-11
- **API Endpoints:** 0 (consumer only)
- **Framework:** React Native (Expo)

## Findings

React Native (Expo) mobile app consuming pyromart Smart API + Authorize.net for payments.

### Configuration
- **Base URL:** `https://dev.pyromart.com` (configurable via Expo manifest)
- **Auth:** Bearer token (AsyncStorage)
- **Payment:** Authorize.net (`https://api.authorize.net/xml/v1/request.api`)

### API Files
- `src/api/BaseQuery.ts` — Custom fetch + axios base query
- `src/api/index.ts` — API module exports
- `src/api/meta.ts` — Meta API
- `src/api/model/base.model.ts` — Base model types

### External API
- Authorize.net XML API for credit card payment processing

## Verdict
No own API endpoints. Mobile client consuming Smart API + Authorize.net.
