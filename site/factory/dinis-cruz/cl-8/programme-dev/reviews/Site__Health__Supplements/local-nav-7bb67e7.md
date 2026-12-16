# Site__Health__Supplements cl-8.health.supplements/local-nav, 9ae60c8..7bb67e7: pass, final, two low findings

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.supplements. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- All 52 pages with the bar show family.json's 5 Supplements links in order plus For clinics; targets exist; local-menu.json equals family.json's menu. Product and ingredient pages come from tools/catalogue.mjs (unchanged) and build_local.py skips them. /start/, /agents/, /admin/ lose their own menu but stay linked from about 50 pages each.

## Findings
- SN-R1 (low, new): at 960 on /admin/, /agents/, /start/ the credit menu's box overlaps the Privacy link; at 320 it overlaps the site name. padding-top 3.5rem below 1100px (Ankle a02ad3a) clears it.
- SN-R2 (low, noted in the range's docs): /products/ and /ingredients/ carry no aria-current on their own link (catalogue.mjs:96 strips it).

## Result
Final for code review: 9ae60c8..7bb67e7 passes; SN-R1 and SN-R2 as follow-ups. Merge also needs cl-8.security.

## SN-R1 reconsidered (19:54Z 16 Dec)
- The keeper cannot reproduce SN-R1 with scripts on (Privacy link at y 116-156, site name at 116-150, clear of the credit at 70-94/96). The review agent measured with JavaScript off, where the header sits higher. With scripts on there is no overlap, so SN-R1 drops to a note: add Ankle's 3.5rem with SN-R2 only if you want the no-script layout clear too. The pass stands, final.
