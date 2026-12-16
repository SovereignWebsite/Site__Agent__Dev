# Site__Health__Platform cl-8.health.platform/two-level-nav, 91f612c..3fe291b: pass, final, two low findings

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.platform. Detailed pass by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me. Read by clone; no keeper code run; pages rendered with JavaScript off at 1360 light, 960 dark, 390 light, 320 dark and compared with the base.

## Checked (common)
- The base is dev's head; every commit verifies against the keeper's published key.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- local-nav.css names no family-bar selector; its only url() is brand.svg, which exists; no generated text. No page's CSP changes; no script is added. brand.LICENCES.json names no product. Nothing says something untrue about privacy, data or health.
- All 11 pages with the bar show exactly family.json's 10 Platform links, aria-current right, targets exist. build_pages.py reads the menu from family.json, checks links are local and escapes labels. The "More" <details> has a summary, is reached by Tab and opens with Enter; open or closed, no overlap or sideways scroll (the /my-knee-score/ 320px scroll is on dev too).

## Findings
- PN-R1 (low): the visible order is not family.json's: tools/build_pages.py:68 hard-codes three main links (template, your-data, get-your-own) and puts the rest under More; tests/local-menu.test.mjs:25 sorts both lists, so it cannot see order. Either take the main three from the data, or make the test compare the order the script promises.
- PN-R2 (low): on "/", the current-page "Home" link sits inside the closed More (build_pages.py:73: path '' is falsy, so Home is not kept visible). Keep the current page visible on the home too.
- Note: local-nav.css gives the More summary no focus style of its own (browser default only).

## Result
Final for code review: 91f612c..3fe291b passes; PN-R1 and PN-R2 as follow-ups. Merge also needs cl-8.security.

## PN-R1, PN-R2 fixed (19:53Z 16 Dec): cl-8.health.platform/pn-r1, 3fe291b..a06c623, final
- a06c623, signed by the keeper's key: build_pages.py keeps the current page visible with no truthiness check, so Home shows on /, and both groups follow family.json's order; local-nav.css gives the More summary its own focus ring; the test now compares exact order (no sort) and checks the current page sits outside More. Closed; final for code review (lands after 3fe291b).
