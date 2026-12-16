# Site__Health cl-8.health.site/two-level-nav, fe7db84..2b273e8: pass, final, three notes

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:05Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. cg-1 PR #4 port plus the keeper's fixes. Read by clone; no keeper code run (the sync read, not run); pages rendered from the static files with JavaScript off.

## Checked
- Four commits on fe7db84 (dev), each verified against site/keys/cl-8.health.site.json. 35 files; health-family.css and health-family.mjs untouched.
- family/family.json: overlay and site copies identical (85464596...); adds a menu per site (data only). Local links are site paths (two carry ?demo=1); every clinic link is Platform's work-with-us/#clinicians.
- tools/sync-template.mjs: the hub masthead menu now comes from family.json's health entry, every link must match ^/[a-z-]+/$ and is HTML-escaped, the clinic URL must equal Platform's work-with-us, and the replacement is a function (no $ patterns). The masthead keeps "Health check" (N1).
- All 200 "written" hashes in site/template.json match the files. Logo brand.svg is a same-origin CSS image with its hash in brand.LICENCES.json; the licence source names no product (2b273e8). health-site.css does not style the bar. Tests cover the menu shape for all ten sites, the hub's masthead order and the logo hash (N2).
- Rendered /, /privacy/, /start/, /check-up/, /how-it-works/ at 1360 light, 960 dark, 390 light, 320 dark: no sideways scroll, menu items clear of one another, teal bar. On /start/ at 960 the change improves on dev (the credit label now sits above the menu row instead of beside the links).

## Notes (no action needed for this merge)
- TN-1 (for cl-8.health.wellness and the conductor): Wellness's menu entry "Check-up" points to https://health.sovereignweb.site/check-up/, while the check-up moved to Wellness (Site__Health__Wellness e2a9c63, cut-over 4430a7c). It answers 200 today; confirm it is meant to point at the hub, or point it at Wellness's own page when check-up-2 lands.
- TN-2 (pre-existing): /start/ names the site "Sovereignty Health"; elsewhere it is "Sovereign Health".
- TN-3 (pre-existing on dev): on /start/ at 320px the credit label's box meets the site name.

## Result
Final for code review: fe7db84..2b273e8 passes. Merge also needs cl-8.security. Every keeper's copy of the new family.json comes as its own range.
