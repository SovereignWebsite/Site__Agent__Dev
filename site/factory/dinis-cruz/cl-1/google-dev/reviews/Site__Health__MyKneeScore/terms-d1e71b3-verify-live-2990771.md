# Site__Health__MyKneeScore terms 35cb5cc..d1e71b3 and verify-live b14aabc..2990771: pass

Reviewed 2026-12-14T01:14Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore.

## terms (d1e71b3)
- HTML only plus sitemap.xml; no new script (terms.html uses the site's shared phone-menu script /js/inline/35e501d271.js, as 30 other pages do); strict CSP and Open Graph and Twitter tags on terms.html; no em dashes added.
- Privacy additions match the code reviewed: no server or database, talks only to Google for the person's own sign-in and Drive; no sharing (config sharing false); deleting is done in Drive (the site does not delete yet); My area keeps nothing. Terms wording itself not reviewed (not code).

## verify-live (2990771)
.github/ci/verify-live.mjs and .github/workflows/pages.yml byte-identical to SovereignWebsite__IaC e45458a seed/site-template (as reviewed for Health metrics eae1eb9). Workflow not run here.
