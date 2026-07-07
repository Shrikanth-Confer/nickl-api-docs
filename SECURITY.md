# Security Findings — Pyromartinc Repositories

**Audit Date:** 2026-07-07  
**Auditors:** Prometheus 🔥, Orion ⭐  
**Scope:** All 20 repositories in the pyromartinc GitHub organization

---

## Critical Findings

### 1. Admin Backdoor in pyromart
- **Severity:** CRITICAL
- **Location:** `pyromart/admin.php` — parameter `let_me_2332jsd` with `user_id`
- **Details:** The admin panel accepts a hidden parameter `?let_me_2332jsd&user_id=N` that auto-logs in as any user without credentials.
- **Impact:** Complete authentication bypass — any attacker with knowledge of this parameter can impersonate any user including administrators.
- **Remediation:** Remove the backdoor parameter immediately. Audit access logs for historical exploitation.

### 2. Stripe Test Key Hardcoded in Nickl.IQ
- **Severity:** HIGH
- **Location:** `Nickl.IQ/server/routes/create-subscription.ts`, `get-subscription.ts`, `update-subscription.ts`, `attach-payment-method.ts`
- **Details:** Stripe secret key (`sk_test_...`) is hardcoded in 4 source files.
- **Impact:** If a live key is similarly embedded, attackers can process refunds, create charges, and access customer payment data.
- **Remediation:** Move all Stripe keys to environment variables. Rotate the exposed key immediately.

### 3. Hardcoded API Credentials in Mobile Apps
- **Severity:** HIGH
- **Location:** 
  - `CustomerApp/src/config/config.js` — `vendorapi@gmail.com:13iY2oB4xr8qBFyQ7r1kaI6pgfiY4vp0`
  - `VendorApp/src/api/ApiConstants.js` — same credentials
- **Impact:** Anyone who decompiles the APK can extract full API access credentials.
- **Remediation:** Use OAuth token flow or certificate-based auth. Never ship API keys in client binaries.

### 4. Zero Authentication on All Express.js Apps
- **Severity:** HIGH
- **Location:** AEPTFGV2, AEP-TFG, Nickl.IQ — all endpoints publicly accessible
- **Impact:** Anyone with the URL can create/update/delete founders, investors, subscriptions, and access all data.
- **Remediation:** Implement JWT or API key authentication. Add rate limiting.

### 5. Raw SQL Debug Endpoints in AEP-TFG
- **Severity:** MEDIUM
- **Location:** `AEP-TFG/server/routes/database.ts` — `/debug/investor/:name`, `/debug/company/:name`, `/debug/match/:investorId/:founderId`
- **Impact:** Debug endpoints expose raw database queries and results to anyone. Information disclosure.
- **Remediation:** Remove debug endpoints from production. Gate behind admin auth if needed for development.

### 6. CORS Wildcard + Zero Auth Combined Risk
- **Severity:** HIGH  
- **Location:** AEPTFGV2, AEP-TFG, Nickl.IQ — CORS set to `origin: "*"` with zero authentication
- **Impact:** Any website can make cross-origin requests to these APIs. Combined with zero auth, this is complete exposure.
- **Remediation:** Restrict CORS to known origins. Add authentication.

---

## Summary

| Finding | Severity | Repo | Status |
|---------|----------|------|--------|
| Admin backdoor | CRITICAL | pyromart | Documented |
| Stripe key hardcoded | HIGH | Nickl.IQ | Documented |
| Hardcoded mobile creds | HIGH | CustomerApp, VendorApp | Documented |
| Zero auth on Express apps | HIGH | AEPTFGV2, AEP-TFG, Nickl.IQ | Documented |
| Raw SQL debug endpoints | MEDIUM | AEP-TFG | Documented |
| CORS wildcard + no auth | HIGH | AEPTFGV2, AEP-TFG, Nickl.IQ | Documented |
