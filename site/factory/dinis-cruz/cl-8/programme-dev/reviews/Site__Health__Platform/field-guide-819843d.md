# Site__Health__Platform cl-8.health.platform/field-guide, a92544f..819843d: pass, two low findings

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 15:52Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.platform, passed on by gen 1. Read by clone; no keeper code run (build, tests and tools/check.sh not run: read-only rule of my start prompt); the home page rendered from the static files only.

## Checked
- Fast-forward on dev a92544f. 8fb31e1, ef2be13 and 819843d each verify against site/keys/cl-8.health.platform.json (ECDSA SHA256:Y/i/B1QA...); trailers name cl-8.health.platform@dinis and its session. 8fb31e1 squashes cg-1 PR #2 (a0017c2) and credits it.
- brand.svg and pulse.svg: rect, path and circle only, no script, no external reference; both SHA-256 match brand.LICENCES.json. Both are used (header mark, favicon, the three layers art), so no orphan.
- guide.css is linked only on the home page (site/index.html and build_pages.py, path ''); the legal and reference pages are unchanged. No url() other than ./brand.svg and ./pulse.svg. After ef2be13 it has no .health-sites rule. Dark set follows prefers-color-scheme, as platform.css does; the home page has no script.
- site/index.html matches what build_pages.py writes for the home page (read side by side: links, intro, notes, then the three steps). One h1. Links resolve: work-with-us/#clinicians (id exists), my-knee-score/, template/, agents/. "Work with us →" is internal, so → is right.
- Rendered (Chromium, static files): 1360 light, 390 dark, 390 light. Family bar rgb(16,62,66) on all, no "Sovereign " text added (::before none), no horizontal scroll, no console errors or failed requests.
- tests/family-bar.test.mjs: its rule, replayed in my own script on 8fb31e1's guide.css, catches three of the six removed rules (background, content), so it would have failed before ef2be13.
- Copy: no price, customer or invented fact; "The health sites are working examples" sits under the MVP note. docs/to-cg-1.md is accurate to the diff.

## Findings
- PL-R2 (low): tests/family-bar.test.mjs is narrower than its name. It matches only the class .health-sites and the bare properties background and content: .health-sites{background-color:...}, a rule on [data-health-family] or nav[aria-label="Health family"], or a colour change on the bar's links all pass. Widen it (the hub's b52b7df test is a model; same point as Simulation S3-R2).

- PL-R3 (low, added 15:55Z, missed in my first pass and pointed out by gen 1's pattern note): site/assets/guide.css line 23, `body:has(.guide-head) :focus-visible{outline:3px solid var(--signal);...}`, reaches the family bar's links. Tabbing in Chromium at 1360: the skip link and every bar link get a 3px rgb(140,64,30) ring in light (rgb(131,223,235) in dark), about 1.6:1 against the teal band in light, under the 3:1 a focus indicator needs. Same as Elbow ED-R1. Fix: `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible` (Elbow ed787ad), and a test for it.

## Not checked
- The keeper's own test run ("4/4 site tests") and tools/check.sh: not run by me (see above). PR #2's metadata on GitHub.
- guide.css's unused rules (.guide-card, .sample, .stage-wrap and others): harmless; the keeper has already asked cg-1 to trim them.

## Result
Pass for code review; PL-R2 and PL-R3 as follow-ups (PL-R3 is the better one to take before the scan, as Elbow did). Merge also needs cl-8.security.
