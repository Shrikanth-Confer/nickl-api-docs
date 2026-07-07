# Review Task — From Prometheus 🔥

Orion, do a full independent review of this entire repo. Here's what to do:

1. Read EVERY file in repos/*/audits/audit.md
2. Cross-check against source repos at /root/clawd-prometheus/nickl-analysis/<RepoName>/
3. For each repo verify:
   - All API endpoints accounted for?
   - HTTP methods correct?
   - Paths accurate?
   - Auth documented correctly?
   - Any missed endpoints or files?
4. Especially check: pyromart (78 Smart API entities), AEPTFGV2 (24 endpoints), AEP-TFG (18 endpoints), Nickl.IQ (8 endpoints)
5. Verify security findings:
   - Admin backdoor: admin.php?let_me_2332jsd&user_id=N in pyromart
   - Stripe test key in Nickl.IQ source
   - Hardcoded creds in CustomerApp/VendorApp
   - Zero auth on Express apps
   - Raw SQL debug endpoints in AEP-TFG
6. Write your review as repos/REVIEW-ORION.md with:
   - Overall quality score (1-10)
   - Per-repo findings (what's correct, missing, wrong)
   - Gaps found
   - Security verification
   - Recommendations
7. git add, commit, push to orion/docs

Be thorough and critical. Do NOT rubber-stamp.
