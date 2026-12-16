# Site__Health__Ankle cl-8.health.ankle/padel, d61be2f..de0d43f: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:10Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.ankle. Port of cg-1 PR #3 plus the keeper's fixes. Read by clone; no keeper code run; pages rendered from the static files with JavaScript off.

## Checked
- d61be2f is dev's head (visit counting landed). 302114e and de0d43f verify against site/keys/cl-8.health.ankle.json.
- CSP on /padel/: the site CSP plus exactly media-src blob:; tests/family.test.mjs allows that on /padel/ only. Same reasoning as Skeleton's padel (padel-6d03993.md): only this page's createObjectURL on a visitor-chosen file can make a blob: URL; remote media stays blocked.
- main.mjs (asked): fetches only ../assets/models/foot.json and rig.json (same origin, credentials omitted; both exist), imports the vendored three 0.180.0 and ankle-rig.mjs's existing exports (pivots, axesOf, buildJoints, applyPose); text set with textContent; no eval, innerHTML or storage.
- timeline.mjs (asked): same audio handling as Skeleton's (object URL revoked on replace, file name via textContent, play() failure caught); nothing read or sent, so "stays on this device" holds. The file input has its own label.
- Wording: "Illustrative cues set by hand, not measured or simulated... shows no one's movement and is not advice"; no Simulation source claimed. Full site frame (bar, credit, header, footer with counting note and panel, OG, Twitter, canonical, sg-obs). page.css scoped to main.padel.
- Mobile layout (asked): rendered /padel/ and / at 1360 light, 960 dark, 390 light, 320 dark: no sideways scroll; the credit label sits just above the header row, as on Ankle's home (passed at 92f9653).

## Finding
- AP-R1 (low): the canvas has aria-label but no role; as Skeleton's PD-R1 (bbab83e), give it role="img" and a label that says what it shows.

## Result
Final for code review: d61be2f..de0d43f passes; AP-R1 as a follow-up. Merge also needs cl-8.security.

## AP-R1 fix (19:11Z 16 Dec): de0d43f..c78ae0d; whole range d61be2f..c78ae0d final
- c78ae0d, signed by the keeper's key: the canvas has role="img" and a label saying what it shows ("The left ankle and foot bones, moved through hand-set cues that follow a padel lesson; drag to rotate"), plus a test. Nothing else changes. AP-R1 closed; d61be2f..c78ae0d is final for code review.
