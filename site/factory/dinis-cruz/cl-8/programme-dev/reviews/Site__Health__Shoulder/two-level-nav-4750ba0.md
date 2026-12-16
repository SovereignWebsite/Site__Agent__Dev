# Site__Health__Shoulder cl-8.health.shoulder/two-level-nav, 295d4fb..4750ba0: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.shoulder. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- All 6 pages show family.json's Shoulder menu, order and aria-current right. build_local.py's docstring is Shoulder's; SC-N1 closed (config.js says v1.4.1).

## Findings
- SHN-R1 (low, new): at 960 on /admin/, /agents/, /start/ the credit menu's box overlaps For clinics by 11x4px; padding-top 3.5rem below 1100px (Ankle a02ad3a) clears it.
- Note: tests/nav.test.mjs runs tools/build_local.py, which writes into site/, so a test run changes files when they drift; prefer a test that only reads.

## Result
Final for code review: 295d4fb..4750ba0 passes; SHN-R1 as a follow-up. Merge also needs cl-8.security.

## SHN-R1 fixed (19:54Z 16 Dec): 4750ba0..d1fec2f; whole range 295d4fb..d1fec2f final
- d1fec2f, signed by the keeper's key: padding-top 3.5rem below 1100px; build_local.py gains --check (reports stale pages, exits 1, writes nothing) and tests/nav.test.mjs uses it, so a test run no longer writes into site/. Closed; final for code review.
