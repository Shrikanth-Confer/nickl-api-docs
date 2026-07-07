# Cross-Repository API Endpoint Matrix

## All API-Bearing Repositories

### pyromart (CS-Cart — 4 API Surfaces)

| API Surface | Entry Point | Entity Count | Methods per Entity | Total Variations |
|-------------|------------|-------------|-------------------|-----------------|
| Core REST API | api.php | 24 | 4 (CRUD) | ~96 |
| v10 Legacy API | api.php/v10 | 15 | 4 | ~60 |
| v20 Legacy API | api.php/v20 | 2 | 4 | ~8 |
| Smart App API (smart_app) | sapi.php | 45 | 4 | ~180 |
| EC Smart App API (ec_smart_app) | sapi.php | 33 | 4 | ~132 |
| **Total** | | **119** | | **~476** |

### Express.js Applications

| Repo | Endpoints | Auth | Database |
|------|-----------|------|----------|
| AEPTFGV2 | 24 | None | Supabase/Prisma |
| AEP-TFG | 18 + 20 debug | None | PostgreSQL/Prisma |
| Nickl.IQ | 8 | None | MariaDB |
| GalaxyDash | 2 (scaffold) | None | None |
| builder-quantum-haven | 2 (scaffold) | None | None |

### Other

| Repo | Framework | Endpoints | Auth |
|------|-----------|-----------|------|
| Pyromart-Products | Django REST | 3 (GET only) | Django admin |
| LZB-Dashboard-Web | Next.js | 1 (POST chat) | None |

### Consumer Apps (No Own API)

| Repo | Consumes | Endpoints Used |
|------|----------|----------------|
| CustomerApp | pyromart sapi.php | 28 entities |
| VendorApp | pyromart api/ (Vn*) | 17 entities |
| mobile | pyromart sapi.php + Authorize.net | ~5 |
| mobile-POS | pyromart sapi.php | 4 modules |
| web-POS | pyromart sapi.php | ~5 |
| tab-POS | pyromart sapi.php | ~5 |
| DillPixelPOS | Paytrace API (external) | N/A |

### No API

| Repo | Reason |
|------|--------|
| NicklpayDash | Empty repository |
| devops | Ansible configs |
| Builder-echo-hub | Frontend only |
| nicklpay-digital-assistant | React + Bedrock client |
| LZB-Dashboard | Python Streamlit |

---

## Grand Total

- **20 repositories** scanned
- **7 repos with API endpoints** (180+ endpoint variations)
- **7 consumer repos** (no own API, consume pyromart)
- **6 repos with no API** (empty/frontend/infra)
- **119+ CS-Cart API entities** in pyromart
- **~476 endpoint variations** in pyromart alone
