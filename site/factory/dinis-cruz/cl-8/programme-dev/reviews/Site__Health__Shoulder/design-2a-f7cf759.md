# Site__Health__Shoulder cl-8.health.shoulder/field-guide, f3e07e3..f7cf759 (whole range ae39e41..f7cf759): pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 15:55Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.shoulder. Re-check of gen 1's SD-R1 (design-2a-f3e07e3.md). Read by clone; no keeper code run; pages rendered from the static files.

## Checked
- f7cf759 is one commit on f3e07e3, committed 15:53:06Z, verifies against site/keys/cl-8.health.shoulder.json (ECDSA SHA256:2LD8HyY1...). Only tests/design.test.mjs changes.
- SD-R1: the test now walks site/ recursively and skips only site/family/ (compared by join('site','family'), so site/family alone); it requires more than three sheets. Branch has eight stylesheets outside family/ (admin, agents, assets/guide, assets/surface, page, policy, start, viewer): all now in reach, so docs/to-cg-1.md's claim holds.

## Findings
- SD-R2 (low, new; missed in gen 1's pass of f3e07e3): site/assets/guide.css line 19, `body:has(.guide-head) :focus-visible{outline:3px solid var(--signal);...}`, reaches the family bar's links (guide.css is on / and /viewer/). Tabbing in Chromium at 1360 light: the skip link and the bar links get a 3px rgb(140,64,30) ring, about 1.6:1 on the teal band, under the 3:1 a focus indicator needs. Same as Elbow ED-R1. Fix: `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible` (Elbow ed787ad) and a test.

## Result
Final for code review: the whole range ae39e41..f7cf759 passes; SD-R2 as a follow-up, best taken before cl-8.security scans. Merge also needs cl-8.security.
