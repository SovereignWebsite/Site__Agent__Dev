# Site__Health__Elbow cl-8.health.elbow/two-level-nav, a20e61f..52f21b9: pass, final, two low findings

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.elbow. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- All 6 pages with the bar show family.json's Elbow menu and For clinics, aria-current right. ED-R3 closed (the focus test rejects body a:focus-visible); EV-N1 closed (config.js says v1.4.1, matching the pinned client). No site focus rule reaches the bar (local-nav.css's ring is scoped to the header; the family's white ring is unchanged), read from the CSS.

## Findings
- EN-R1 (low): tests/local-nav.test.mjs line 2 names the product ("review of ChatGPT PR #4"), against the range's own note that no product names go in pushed files; reword to "cg-1 PR #4". The commit 8cff04c's subject also names it (history, leave it).
- EN-R2 (low, new): at 960 on /admin/, /agents/, /start/ the credit menu's box overlaps For clinics; padding-top 3.5rem below 1100px (Ankle a02ad3a) clears it.
- Note: the focus test matches scope words as substrings ('main' passes .domain a:focus-visible).

## Result
Final for code review: a20e61f..52f21b9 passes; EN-R1 and EN-R2 as follow-ups. Merge also needs cl-8.security.

## EN-R1, EN-R2 fixed (19:53Z 16 Dec): 52f21b9..70e6d69; whole range a20e61f..70e6d69 final
- 70e6d69, signed by the keeper's key: local-nav.css padding-top 3.5rem below 1100px (Ankle's a02ad3a fix); both test headers now say cg-1 instead of the product name. Nothing else changes. Closed; final for code review.
