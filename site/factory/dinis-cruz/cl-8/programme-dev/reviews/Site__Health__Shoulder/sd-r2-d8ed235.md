# Site__Health__Shoulder cl-8.health.shoulder/field-guide, f7cf759..d8ed235 (whole range ae39e41..d8ed235): pass, final

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 15:57Z, on Dinis's words 02:46:00Z (all health sites). Re-check of SD-R2 (design-2a-f7cf759.md). Read by clone; no keeper code run; home page rendered from the static files.

## Checked
- d8ed235 verifies against site/keys/cl-8.health.shoulder.json (ECDSA SHA256:2LD8HyY1...). Changes: guide.css line 19 and one test.
- guide.css focus rule now `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible`, Elbow's shape. Tabbing in Chromium at 1360: skip link and bar links keep the browser's ring; credit and header get the site's ring.
- The new test requires every :focus-visible selector in guide.css to end with that :is(); the old rule fails it.

## Result
Final for code review: the whole range ae39e41..d8ed235 passes; SD-R1 and SD-R2 closed. Merge also needs cl-8.security.
