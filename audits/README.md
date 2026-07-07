# pyromartinc API Endpoint Audits

## Summary

Audited all 20 repos in the pyromartinc GitHub organization on 2026-07-07.

## Repos with Backend API Endpoints

| Repo | Stack | Endpoints | Auth | Audit File |
|------|-------|-----------|------|------------|
| **pyromart** | CS-Cart Multi-Vendor PHP | ~300+ | API key (core), token (storefront), **admin backdoor** | [pyromart.md](./pyromart.md) |
| **AEP-TFG** | Express + TypeScript | 49 | ❌ None | [AEP-TFG.md](./AEP-TFG.md) |
| **AEPTFGV2** | Express + TypeScript + Prisma | 22 | ❌ None (X-API-Key forwarded but not validated) | [AEPTFGV2.md](./AEPTFGV2.md) |
| **Nickl.IQ** | Next.js + Stripe | 8 | ❌ None | [Nickl.IQ.md](./Nickl.IQ.md) |
| **Pyromart-Products** | Django + Firework | 6 | ❌ None | [Pyromart-Products.md](./Pyromart-Products.md) |
| **builder-quantum-haven** | Express + TypeScript (template) | 2 | ❌ None | [builder-quantum-haven.md](./builder-quantum-haven.md) |
| **GalaxyDash** | Express (template) | 2 | ❌ None | [GalaxyDash.md](./GalaxyDash.md) |
| **Builder-echo-hub** | Netlify Functions | 1 (disabled) | N/A | [Builder-echo-hub.md](./Builder-echo-hub.md) |

## Repos with Client-Only API Consumption (No Backend)

| Repo | Stack | Notes |
|------|-------|-------|
| CustomerApp | React Native | ⚠️ Hardcoded API credentials |
| VendorApp | React Native | ⚠️ Hardcoded API credentials |
| mobile | React Native | API client layer |
| mobile-POS | React Native | API client layer |
| tab-POS | React Native | API hooks |
| web-POS | React Native | API hooks |
| LZB-Dashboard | Python scripts | Data processing only |
| LZB-Dashboard-Web | Next.js | Frontend only |
| NicklpayDash | — | Empty/no backend |
| devops | — | Infra only |

See [client-only-repos.md](./client-only-repos.md) for details on consumed endpoints.

## Critical Security Findings

1. **pyromart** — Admin backdoor (`let_me_2332jsd` param), exposed adminer.php, phpinfo, hardcoded Clover API creds
2. **Nickl.IQ** — Hardcoded Stripe secret keys, customer billing data exposed, zero auth
3. **AEP-TFG** — 20+ debug endpoints with raw SQL execution, GET requests performing writes, CORS `*`
4. **AEPTFGV2** — Passwordless founder login, no auth on CRUD, wide-open CORS
5. **CustomerApp / VendorApp** — Hardcoded API credentials in client bundles
6. **Universal** — Zero authentication across all repos except pyromart's partial API key scheme