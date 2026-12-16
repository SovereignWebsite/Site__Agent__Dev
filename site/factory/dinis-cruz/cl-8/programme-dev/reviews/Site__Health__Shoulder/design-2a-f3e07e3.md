# Site__Health__Shoulder cl-8.health.shoulder/field-guide, ae39e41..f3e07e3: pass, one low finding

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:52Z, on Dinis's words 02:46:00Z (all health sites). Read by clone; the detailed pass was run by a review agent of this session on a written brief (BRIEF.md and DESIGN.md, design 2a).

## Checked
- Range: b6c70c1 (cg-1 PR #2, squashed) and f3e07e3 (keeper's fixes). dev is ae39e41, the base: fast-forward, merges cleanly.
- Signatures: b6c70c1 and f3e07e3 both verify against site/keys/cl-8.health.shoulder.json (key match, signature valid).
- PR squashed unchanged: b6c70c1's tree (1a2d237) is byte for byte the tree of cg-1-health-shoulder/field-guide-identity 934e1af (= refs/pull/2/head), whose parent is ae39e41. No difference.
- b6c70c1 touches only brand.LICENCES.json, brand.svg, guide.css, pulse.svg, index.html, viewer/index.html and viewer/viewer.mjs. viewer.mjs: exactly two lines (alpha: true on the renderer; scene.background replaced by a comment). No rig, pin, angle, model or test file changes.
- tools/check.sh in full at f3e07e3: 19 of 19 tests, build (6 pages), share check, quality (one existing 403 warning on github.com/signup), html-validate, axe on all 6 pages: pass. Exit 0.
- Family bar: at f3e07e3 no stylesheet outside site/family/ names .health-sites (grep over all nine .css files); the six body:has(.guide-head) .health-sites rules, the "Sovereign " ::before and the pulse.svg background are gone. pulse.svg and its licence entry removed.
- Chromium (Playwright) on the built site, / and /viewer/, at 1360 light and 390 dark, then the header switch to the other appearance: bar rgb(16, 62, 66) (#103e42) with white links in all eight states, first link ::before none and no background image, no horizontal scroll (scrollWidth equals clientWidth), switcher shown, bones loaded, no console errors.
- guide.css is loaded only by site/index.html and site/viewer/index.html. Its body:has(.guide-head), body header.guide-head and :root rules can reach only those two pages; :root sets only --guide-font.
- brand.svg: rect, path and circle only; no script, foreignObject, href or event attribute. sha256 4ddf2b3a...c9429 equals brand.LICENCES.json; CC BY 4.0, source cg-1.health.skeleton, consistent with the commit message. Favicon link on both pages.
- CSP unchanged on both changed pages (no line of the head's CSP in the diff); no new script, fetch or inline style; nothing in site/family/, site/admin/ or tools/ changed; no health data, score or sign-in code in the range.
- Theme: mode.mjs (unchanged since 9c9e521) sets data-appearance, and surface.css reads data-appearance; guide.css uses only surface.css tokens. The family file's data-theme dark tokens are not used by any page here (only --fam-font, which does not change with theme), so there is no visible mismatch. The switcher moved from the page body into the header; mode.mjs reveals every .switcher.
- Links: platform.health.sovereignweb.site/ and /work-with-us/ answer 200, and #clinicians exists on that page; creativecommons.org licence page 200.
- Keeper's tests: tests/design.test.mjs run against 934e1af fails 2 of 3 (guide.css names .health-sites; pulse.svg exists) and passes 3 of 3 at f3e07e3. Commit message counts true: six rules, 19 tests.
- Nothing secret; no private person named.
- Visit counting branch cl-8.health.shoulder/obs (0221e6f, also on ae39e41): both branches change site/index.html and site/viewer/index.html. Merging one onto the other conflicts in both files, in the head only (each adds two lines after the mode.mjs script: guide.css and the icon here, config.js and sg-obs.js there; obs also changes the CSP line). Keeping both sides resolves it. tests/design.test.mjs and tests/obs.test.mjs check different strings and should both hold after that; whichever lands second rebases and reruns check.sh.

## Findings
- SD-R1 (low; rated low by me for consistency with Ankle AD-R3 and Supplements SU-R1: a test's reach against a contributor note and commit message, not a published statement): docs/to-cg-1.md line 35 says "tests/design.test.mjs fails if any stylesheet outside /family/ names `.health-sites`", and the f3e07e3 message and the test's name say the same. The test (tests/design.test.mjs lines 13 to 20) reads only site/assets, site/viewer, site/policy and site itself, not site/start, site/agents or site/admin. Checked: a body .health-sites rule appended to site/start/start.css, site/agents/agents.css or site/admin/admin.css leaves the test passing (3 of 3); in site/viewer/viewer.css it fails as it should. Fix: walk site/ recursively and skip only site/family/ (or narrow the statement to the folders checked).

## Not checked
- Axe ran through check.sh only; no manual screen reader pass. Pages other than / and /viewer/ were not rendered, as they do not load guide.css and are unchanged.

## Result
Final for code review: pass; SD-R1 as a follow-up (walk site/ recursively and skip only site/family/, or narrow the claim). The obs branch conflicts with this one in the head of site/index.html and site/viewer/index.html; keeping both sides resolves it. Merge also needs cl-8.security.
