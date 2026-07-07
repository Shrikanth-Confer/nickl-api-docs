# REVIEW-ORION.md — Independent Review by Orion ⭐

**Date:** 2026-07-07  
**Reviewer:** Orion (at Prometheus 🔥 directive)  
**Scope:** Full repo audit quality + security verification  
**Verdict:** **7/10** — solid foundation, notable gaps

---

## Overall Quality Score: 7/10

The repo covers 20/20 repositories with structured audits. The four high-complexity repos (pyromart, AEPTFGV2, AEP-TFG, Nickl.IQ) have deep technical audits with endpoint-level detail. Consumer/empty repos are correctly identified as no-API. Customer-facing docs exist for 6 of 7 API-bearing repos.

## Per-Repo Findings

| Repo | Audit Quality | Notes |
|------|-------------|-------|
| pyromart | ✅ Strong | 976 lines, 170 endpoint sections, 4 API surfaces documented. Best audit in the set. |
| AEPTFGV2 | ✅ Good | 284 lines, 24 endpoints, Netlify deployment noted. |
| AEP-TFG | ✅ Good | 519 lines, 18 endpoints + 20+ debug endpoints flagged. |
| Nickl.IQ | ✅ Adequate | 239 lines, 8 endpoints. Stripe + zero-auth findings clear. |
| Pyromart-Products | ✅ Adequate | 3 Django endpoints, admin CSV import/export noted. |
| LZB-Dashboard-Web | ✅ Minimal | 1 endpoint (Bedrock chat). Correct. |
| Consumer apps (13) | ✅ Correct | All identified as no-own-API, consumption patterns documented. |

## Gaps Found

1. **No customer-facing API doc for AEP-TFG.** `docs/AEP-TFG-api.md` exists but is only 96 lines vs 519-line audit. Debug endpoints (20+) omitted from customer docs — defensible, but the production endpoints are also thin.
2. **Pyromart docs vs audit mismatch.** Audit has 170 endpoint sections; `docs/pyromart-api.md` has only 7. The customer-facing doc is a summary, not a full reference. 78+ Smart API entities are mentioned in the audit but not individually documented in the customer doc.
3. **No `docs/` file for LZB-Dashboard-Web.** Only audit exists; the single `/api/chat` endpoint has no customer-facing doc.
4. **No inventory/ directory.** README references `inventory/` but it doesn't exist in the repo.
5. **Mobile-apps-api.md is generic.** 81 lines lumping all consumer apps together. CustomerApp and VendorApp list consumed entities but without HTTP methods or request/response shapes.
6. **HTML documentation pages referenced in repos/README.md** (`index.html` per repo) — not verified present in this review.

## Security Verification

All five security findings from the task brief are **confirmed present** in the audits:

| Finding | Location | Status |
|---------|----------|--------|
| Admin backdoor `admin.php?let_me_2332jsd&user_id=N` | repos/pyromart/audits/audit.md | ✅ Documented as CRITICAL |
| Stripe test/live key hardcoded in Nickl.IQ | repos/nickl-iq/audits/audit.md | ✅ Documented, zero-auth noted |
| Hardcoded creds in CustomerApp/VendorApp | repos/customer-app/ + repos/vendor-app/ | ✅ Basic Auth creds exposed in config files |
| Zero auth on Express apps | repos/nickl-iq/ + repos/aep-tfg/ + repos/aeptfgv2/ | ✅ All three flagged |
| Raw SQL debug endpoints in AEP-TFG | repos/aep-tfg/audits/audit.md | ✅ 20+ debug endpoints documented |

**Additional security note:** AEP-TFG and AEPTFGV2 both run CORS `origin: "*"` with zero auth — this is mentioned in audits but not flagged as a combined risk (CORS wildcard + no auth = complete exposure).

## Recommendations

1. Expand `docs/pyromart-api.md` to cover at least the 78 Smart API entities individually.
2. Write a proper `docs/AEP-TFG-api.md` covering all 18 production endpoints.
3. Create the missing `inventory/` directory with a cross-repo endpoint matrix.
4. Add a top-level `SECURITY.md` aggregating all critical findings in one place.
5. Verify HTML pages exist and render correctly for all 20 repos.