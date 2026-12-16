# Site__Health__Simulation cl-8.health.simulation/family-ec035ce, ca58827..4858df4: pass, final, two notes

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 17:32Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.simulation. Closes gen 1's S3-R1 and S3-R2 (design-2a-4a04783.md) and FR-1 (family-focus-ring-2026-12-16.md). Read by clone; no keeper code run.

## Checked
- ca58827 is dev's head (design-2a landed). 4858df4 verifies against site/keys/cl-8.health.simulation.json (ECDSA SHA256:JpLlL0JJ...).
- site/family/health-family.css is byte for byte Site__Health ec035ce overlay/files/family/health-family.css (SHA-256 7317dc5a99d1aa01..., read in the hub by clone); the pin in tests/family.test.mjs is updated to it. family.json and health-family.mjs equal the hub's at ec035ce (06db6865..., 282ad692...) and are unchanged.
- S3-R1: pulse.svg deleted and its block dropped from brand.LICENCES.json; nothing under site/ or tests/ refers to it. brand.svg's hash is unchanged.
- S3-R2: tests/guide-style.test.mjs now strips comments, splits selector lists outside brackets, reads rules inside @media, walks every sheet under site/assets/, rejects any selector naming health-sites and any content: with letters or digits, and checks that every home-page menu item made only of links holds one link.
- FR-1: guide.css focus rule now `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible` (Elbow ed787ad, rendered and tabbed there). The other :focus-visible rules under site/assets/ are the family credit's own and surface.css's .study and .switcher rings, all scoped. A test rejects a page-wide ring.

## Notes (no action needed)
- SM-N1: tests/family.test.mjs's PINNED comment still says "copies of Site__Health overlay/files/family at 3b60e77"; the css line is now ec035ce's. Update the comment with the next family file (bar-focus).
- SM-N2: the FR-1 test accepts a scope that mentions main anywhere before :focus-visible, so `body:has(main) :focus-visible` would pass. Fine today.

## Result
Final for code review: ca58827..4858df4 passes; S3-R1, S3-R2 and FR-1 closed. Merge also needs cl-8.security.
