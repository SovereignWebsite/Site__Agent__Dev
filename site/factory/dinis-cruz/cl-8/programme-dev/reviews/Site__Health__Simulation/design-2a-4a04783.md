# Site__Health__Simulation cl-8.health.simulation/design-2a, 8dc4716..4a04783: pass, two low findings

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:49Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.simulation. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (S3-R1).

## Checked
- Fast-forward on dev 8dc4716. 77adfe2 (cg-1 PR #3 squashed; tree identical to 9fcaa4b, which is unsigned) and 4a04783 verify against site/keys/cl-8.health.simulation.json; the keeper signs for the squash.
- Full tools/check.sh with axe on 13 pages: 80 of 80 tests.
- guide.css loads only on the home page and every selector needs a home-only class: no leak. The switcher sits only in the header; mode.mjs finds it; toggling works at 1360 light and 390 dark.
- Field notes match the controls (ankle slider, "Depth and assumptions", Reference and Limited); "Read how it works" link exists.
- No family, runs, data or CI file and no CSP line changed; no new script. SVGs hold only rect, path and circle; licence hashes match. For clinics target answers 200 with id="clinicians".
- The new test fails on 77adfe2 and passes at head. Chromium: family bar teal rgb(16,62,66), no "Sovereign " text, no horizontal scroll, no console errors. S3-1 and S3-2 fixes correct. Nothing secret.

## Findings
- S3-R1 (low): site/assets/pulse.svg is no longer used anywhere (its only use was the removed bar rule), yet brand.LICENCES.json still describes it. Delete it and its block, or say it is kept for later.
- S3-R2 (low): tests/guide-style.test.mjs is narrower than its names: test 1 bans only the literal ".health-sites" (a [data-health-family] or nav[aria-label="Health family"] rule would pass); test 2 rejects one exact string and does not check "once" or the footer. Widen both (the hub's b52b7df test is a model).

## Not checked
- PR #3's metadata through the GitHub API; the cg-1 identity named in the message.

## Result
Final for code review: pass; S3-R1 and S3-R2 as follow-ups. Merge also needs cl-8.security.
