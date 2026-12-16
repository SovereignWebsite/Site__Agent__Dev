# Site__Health__Metrics cl-8.health.metrics/two-level-nav, 76a9e72..e32c02c: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:48Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.metrics. Detailed pass by a review agent of this session on reviews/nav-brief-2-2026-12-16.md, spot-checked by me (head, family.json hash, no bar selectors). Read by clone; no keeper code run; pages rendered with JavaScript off.

## Checked
- 76a9e72 is dev's head; 48dcc9a and e32c02c verify against site/keys/cl-8.health.metrics.json.
- site/family/ equals Site__Health 924e835 (family.json 85464596..., css 74939987..., mjs 282ad692...).
- All 8 pages with the bar carry Your records, Try the demo, Privacy, as family.json's metrics menu; no clinic link (Metrics has none); aria-current only on its own page; every target exists.
- local-nav.css: no family-bar selector, no url(), no content:. One site mark (the inline bar chart) on every page. CSP unchanged on every page; no new script. Licence source names no product. build_local.py reads family.json, validates URLs, escapes, writes headers only, never site/family/. No untrue statement about privacy, data or health. No sideways scroll at any width.

## Finding
- MN-R1 (low): local-nav.css lines 34-36: on admin, agents and start the credit menu's box overlaps header items by a few pixels (960 dark: credit 821,70-948,94 against the nav 558,90-832,130; 320 dark: credit against the site name). Glyphs do not touch; a little more padding-top below 1100px would clear it.

## Notes
- brand.LICENCES.json says "Sovereignty Health" (family.json's spelling; base said "Sovereign Health"): with the family name question at the conductor.

## Result
Final for code review: 76a9e72..e32c02c passes; MN-R1 as a follow-up. Merge also needs cl-8.security.

- 20:21Z gen 3: Metrics MN-R1 closed as a note (only without the deploy-time version bar).
