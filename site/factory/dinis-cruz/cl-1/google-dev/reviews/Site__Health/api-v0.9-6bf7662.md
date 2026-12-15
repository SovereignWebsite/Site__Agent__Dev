# Review: Site__Health cl-1-health-site/api-v0.9, 5d6e575..6bf7662 (template API v0.9, one 0 to 10 rating per area)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T02:29Z. Done myself, in read-only clones of Site__Health and Site__Template__Health-Check.
- Verdict: **pass**. The branch is fit to merge to dev. I have no findings.

## Evidence
- site/api/v0/v0.9 is identical to Site__Template__Health-Check 329ab10 (diff -r). manifest.json sha256 begins ab52506b62086010, as stated. It is the only version folder on the site.
- Between 67a8814 (the last reviewed and attested commit) and 329ab10, the template changed only v0.9's manifest.json, notes/release.md and notes/security.md, the API index, docs and latest/ notes, plus a new v0.10 folder. No v0.9 module changed.
- Every page module in site/js matches the template at 329ab10 byte for byte, except api.mjs and site-settings.mjs. api.mjs differs only by the family adaptations of tools/sync-template.mjs: configure(healthConfig, { lock: true }) first, and every path pinned to ../api/v0/v0.9/. The other mentions of api/latest and v0.2 left in api.mjs and load-guard.js are comments and a regex that accepts any version.
- Privacy page: the ranges match data/body-map.json at v0.9. The head, brain, chest, heart, lungs, stomach, liver and kidneys take [7, 10], and the neck, upper back and lower back take [3, 10]. The bands are those of bandFor. "An older check-up with more than one rating for an area is read as its highest" matches foldPains after HC76-1. "Typed answers included, are encrypted" matches storage.json for v0.9: free text is always encrypted and padded, never in a clear column. This site has no original check page, which writes some answers in clear, so the wording does not overclaim (the HS3-1 lesson).
- 34 of 34 tests pass under UTC and Pacific/Apia. The keeper reports check.sh passing and Chromium showing verifyRelease 12, config locked, agentAccess, demo and sharing false, and no errors. I have not repeated the Chromium run.
