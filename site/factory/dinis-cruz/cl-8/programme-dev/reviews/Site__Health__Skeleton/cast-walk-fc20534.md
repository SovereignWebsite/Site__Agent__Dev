# Site__Health__Skeleton cl-8.omkneehealth.skeleton/cast-walk, 4cbf751..fc20534: pass, five low findings

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 02:52Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.skeleton. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (SK-R2, SK-R5).

## Checked
- One commit; dev cf22b30 adds only a key file; merges cleanly.
- Signature: fc20534 verifies against site/keys/cl-8.omkneehealth.skeleton.json.
- Full tools/check.sh: 34 of 34 tests, build (10 pages), share check, quality, html-validate and axe on all 10 pages pass. Both pages loaded in headless Chromium: no errors, only same-origin requests, no storage, no cookies.
- CSP on both pages: default-src 'none', self only, font-src 'self', no 'unsafe-inline', no inline script, style or handler; walk.mjs writes textContent only.
- three.js: only /assets/vendor/three/0.180.0/; three.module.min.js, three.core.min.js and LICENSE.txt match the npm three@0.180.0 tarball byte for byte (registry integrity checked). No external fetch. "Information, not medical advice" on both pages.
- GLB parsing (keeper's point): typed arrays bound every read, so a malformed same-origin file throws and the render fails; tested in Chromium with a 1e9-count accessor (RangeError, page responsive) and a gzip bomb (one large temporary allocation, then a parse error; no hang). Only someone who can commit to the repository could place such a file, so no bounds check is needed for security; a magic-number and size check would only give clearer errors.
- mode.mjs (keeper's point): no storage, nothing sent; the choice lasts for the page view.
- Home page and walk.mjs (keeper's point): the hero holds the viewer, so walk.mjs must load while the hero stays. Cost on first visit: about 3 MB of gzipped models (about 4.5 MB inflated), three.js, 80 KB of motion data, and a render loop that keeps running off-screen unless reduced motion is set. Acceptable or not is a design call for the owner: options are lazy loading on view or click, no autoplay on "/", or pausing off-screen.
- PR #13 (refs/pull/13/head 3f853d9) matches the commit message; walk.mjs, mode.mjs and docs/family-review/ are identical to it; only the listed port changes. Nothing secret.

## Findings (all low)
- SK-R1: walk.mjs lines 4 to 296: most of createTwin never runs (camera, project, pick, frame, twinSurface); build() still computes unused profiles; other leftovers (kneeParts, an empty joint group, a "Knee VR" label, an unused loadScene argument). Remove the dead code.
- SK-R2: walk.mjs line 544 shows "The model needs WebGL" for every load failure, including a missing file or a bad model. Use a neutral message.
- SK-R3: walk.mjs 457 and 548: bone colours repaint only when data-appearance changes; a system light/dark switch with no visitor choice leaves them on the old scheme. Listen to prefers-color-scheme changes.
- SK-R4: mode.mjs line 8 sets data-appearance while the family stylesheet switches on data-theme; harmless here, but a second theme attribute against the family review's "single theme switch". Use data-theme or say why not.
- SK-R5: experiments/cast/index.html line 70: the copied hero's "Open the walking reveal" links to the page itself. Drop it or point it elsewhere.

## Not checked
- PR #13 through the GitHub API (read through refs/pull/13/head); hashes of review captures not in the repository; real GPUs, touch devices and live headers.

## Result
Pass for merge; SK-R1 to R5 as follow-ups, and the home-page cost is the owner's call. Merge also needs cl-8.security.

## Addendum, 03:06Z: cast-followups 01599df..dc07709 (cast-walk landed as 01599df): pass, two new low findings
- dc07709 verifies against site/keys/cl-8.health.skeleton.json. Full check.sh incl. axe on 10 pages; Chromium (SwiftShader) on both pages: every view, play and slider work; no errors, same-origin only, no storage.
- Closed: SK-R1 (walk.mjs 447 lines, the unused twin code gone, the Reveal tour still works); SK-R2 (neutral message); SK-R3 (a prefers-color-scheme switch repaints the bones; proved by removing the listener); SK-R4 (data-theme throughout, family tokens follow, no data-appearance selector left); SK-R5 (link to "/"). Home-page cost: at 390x300 no model is fetched and no frame is drawn before the canvas is on screen; off screen the loop stops; a visitor's pause is kept; reduced motion does not autoplay.
- SK-R6 (low): the IntersectionObserver at the end of walk.mjs calls the default view() the first time the canvas is on screen, because view() itself never sets started; a view picked before then (easy on a phone, the buttons sit above the canvas) is replaced: reproduced at 390x300, Spine became Full skeleton. Fix: set started in view(), or only call the default when no view was chosen.
- SK-R7 (low): the message says the unused loadScene argument is gone, but loadScene(which) (line 210) still takes it; snapshot (line 94) and the always-empty joint group are also unused. Remove or reword.

## Addendum: dc07709..4fb2208: pass, SK-R6 and SK-R7 closed (range 01599df..4fb2208)
- Checked by me. 4fb2208 verifies against cl-8.health.skeleton's key; only walk.mjs changes (12 in, 17 out); node --check clean. SK-R6: view() sets started, the observer calls the default only when none was chosen; in Chromium at 390x300, no model before any choice, Spine picked before scrolling stays "Spine and pelvis" with the Spine button pressed after the canvas comes into view, 7 models loaded, no errors. SK-R7: loadScene's argument, getModel's isJoint parameter (every caller passed false, so no behaviour change), the joint group, snapshot and the dead elbow test are gone. Trade-off noted by the keeper: choosing a view before the figure is on screen loads the model at once, which follows the visitor's choice.
