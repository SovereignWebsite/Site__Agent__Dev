# Site__Health__Wellness cl-8.health.wellness/nav-3, 9ea1c2f..9ef209c: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.wellness. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- All 5 pages with the bar show Check-up, Start here, Use with your AI and For clinics, aria-current right; tools/local-menu.json equals family.json's wellness menu. build_local.py matches header.top only (never header.mast), validates and escapes, never writes site/family/.

## Findings
- WN-R1 (low, new): at 960 on /admin/, /agents/, /start/ the credit menu's box (821,70-948,94) overlaps the For clinics button (719,90-832,130). Ankle fixed the same with padding-top 3.5rem below 1100px (a02ad3a).
- Note: build_local.py reads and writes with the default encoding; pass encoding='utf-8' (the menu has a ↗).
- Note: when the cut-over family.json (Site__Health wellness-cutover-family) lands, this menu changes to the check-up masthead's links.

## Result
Final for code review: 9ea1c2f..9ef209c passes; WN-R1 as a follow-up. Merge also needs cl-8.security.

## WN-R1 fixed (19:54Z 16 Dec): 9ef209c..12a60bf; whole range 9ea1c2f..12a60bf final
- 12a60bf, signed by the keeper's key: padding-top 3.5rem below 1100px; build_local.py reads and writes UTF-8. Nothing else. Closed; final for code review.
