# Site__Health__Wellness cl-8.health.wellness/design-2a, 781acb2..1da75da: pass, four low findings (land the check-up first)

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:50Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.wellness. Read by clone; the detailed pass was run by a review agent of this session on a written brief.

## Checked
- Range dfb99c3, 1da75da; dev is still 781acb2, so it is a fast-forward. Both verify against site/keys/cl-8.health.wellness.json (key match, signature valid); the keeper signs for the squash.
- dfb99c3 is cg-1 PR #2 squashed unchanged: refs/pull/2/head is 5c12f03, and git diff 5c12f03 dfb99c3 is empty (index.html, guide.css, brand.svg, pulse.svg, brand.LICENCES.json).
- Full tools/check.sh at 1da75da: 6 of 6 tests (the keeper's count holds), build (5 pages), share check, quality (no em dashes, leak scan, no cookies), html-validate and axe on all 5 pages pass. Warnings only: the seed share card, github.com/signup answers 403.
- W2-1: exactly the six .health-sites rules are gone (git diff 5c12f03 1da75da). No stylesheet outside site/family/ names .health-sites; no generated text on the bar. W2-2: the dark and light sets now key on data-theme; the family CSS reads data-theme, and the check-up branch's health-theme.js sets data-theme. This seed page has no switch, so dark follows the system setting.
- The keeper's tests/family-bar.test.mjs: both tests fail on 5c12f03 and pass at head.
- guide.css loads only on site/index.html; its body:has() and :root rules therefore reach no other page.
- brand.svg and pulse.svg hold only rect, path and circle: no script, foreignObject, href or event attribute; both sha256 match brand.LICENCES.json.
- CSP line on index.html unchanged (default-src 'none', no 'unsafe-inline'); no new script or fetch; no file under site/family/, site/api/ or any sign-in or data code changed.
- Links: health.sovereignweb.site/check-up/, /visit/ and /visit/?example=1, platform.health.sovereignweb.site/work-with-us/ and the CC BY 4.0 page answer 200; the platform page has id="clinicians".
- Chromium at 1360 light and 390 dark on the home page: family bar rgb(16,62,66) with white links and no ::before content, no horizontal scroll, no console errors; the look matches the target.
- docs/to-cg-1.md claims hold: six rules removed, the test, data-theme, and "the check-up areas you name are exactly the five in the questions" (questions.json v0.9: Activity, Food and drink, Habits, Sleep, Wellbeing).
- Nothing secret; no private person named.

## Findings
- WD-R1 (low, sequencing): the check-up branch (6b5c022, passed) rebuilds site/index.html from overlay/pages/check-up.html. A trial merge of this branch onto it conflicts in site/index.html, and after taking the check-up's built page, its test 52 ("one generated dark sheet per stylesheet") fails because site/assets/guide.css has no site/assets/dark/guide.css (55 of 56). So landing design-2a first is not harmful to visitors, but it is mostly wasted: the look lives only until the check-up lands, and it hands the check-up landing a conflict, a failing test and four orphan files (guide.css, brand.svg, pulse.svg, brand.LICENCES.json) to delete or move. Suggested: land the check-up first, then bring this look into overlay/pages/check-up.html with guide.css in overlay/files/assets/ (as docs/to-cg-1.md already asks cg-1); keep tests/family-bar.test.mjs, which passes on the trial merge.
- WD-R2 (low): site/assets/pulse.svg is no longer used. Its only reference is guide.css line 88 (.guide-layers li:first-child::before), and no page has .guide-layers; the bar rule that used it was removed in W2-1. Lines 40 to 50 (.stage-wrap, canvas.stage, .views, .figs) and 85 to 92 (.guide-layers) are likewise dead on this page. Delete pulse.svg and its block in brand.LICENCES.json, or say it is kept for later.
- WD-R3 (low): site/assets/brand.LICENCES.json "source" says "Original Sovereign Health identity, cg-1.health.skeleton" (the family is Sovereignty Health) and names no licensor for CC BY 4.0. The keeper's own note in docs/to-cg-1.md asks cg-1 for both next time; the file lands with them. Suggested: fix the name in the file now, or record that it waits for cg-1.
- WD-R4 (low): tests/family-bar.test.mjs is narrower than its comment: test 1 bans only the literal ".health-sites" under site/assets/ (a nav[aria-label="Health family"] rule, or a rule in site/page.css, would pass); test 2 only rejects "data-appearance" and does not check data-theme is used. Widen as the hub's b52b7df does.

## Not checked
- PR #2's metadata through the GitHub API (not reachable from this session), so the cg-1 identity named in dfb99c3 and the licence file (cg-1.health.skeleton) is unconfirmed. Whether the check-up's generated dark sheets would double-turn guide.css's own data-theme dark set once it moves into overlay/.

## Result
Final for code review: pass; the branch is correct as it stands. Recommended order: land the check-up first and move this look into overlay/ (WD-R1); WD-R2 to R4 as follow-ups. Merge also needs cl-8.security.
