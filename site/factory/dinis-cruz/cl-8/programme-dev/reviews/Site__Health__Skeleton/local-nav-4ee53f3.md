# Site__Health__Skeleton cl-8.health.skeleton/local-nav, a345866..4ee53f3: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.skeleton. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- The 6 pages with the site header show family.json's Skeleton menu in order, aria-current right, targets exist; build_local.py reads family.json directly. The padel link stays on the home. At 390 "Use with your AI" wraps to a second row, readable, no overlap.

## Findings
- SKN-R1 (low, new): at 960 on /admin/, /agents/, /start/ the credit menu's box overlaps "Use with your AI"; padding-top 3.5rem below 1100px (Ankle a02ad3a) clears it.
- Note (pre-existing): /experiments/atlas/ (a menu target), /experiments/atlas-01/, its plan.html, /experiments/family/ and /padel/ carry the bar but a plain header, so no site menu.

## Result
Final for code review: a345866..4ee53f3 passes; SKN-R1 as a follow-up. Merge also needs cl-8.security.

## SKN-R1 fixed (19:53Z 16 Dec): 4ee53f3..ba77c34; whole range a345866..ba77c34 final
- ba77c34, signed by the keeper's key: one rule, padding-top 3.5rem below 1100px for headers without guide-head (guide.css already places the credit in flow on / and /experiments/cast/). Closed; final for code review. The pages with the bar but no site menu can come as a separate small branch.
