# Site__Health__Metrics cl-8.health.metrics/family-bar-focus, 9ffc930..2b7a026: pass, final

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:28Z, on Dinis's words 02:46:00Z (all health sites). Asked by the keeper. Read by clone; no keeper code run.

## Checked
- 9ffc930 is dev's head (field-guide landed as a562e34). One commit, signed by the keeper's published key (site/keys/, verified with ssh-keygen).
- All six family files (family.json, health-family.mjs, health-family.css, both fonts, OFL.txt) are byte for byte Site__Health 7c73a03 overlay/files/family, compared file by file in the hub by clone. health-family.css (SHA-256 74939987...) only adds lines against the site's previous copy; the added bar ring is the one I passed at the hub (bar-focus-7c1ca90.md, 0bfbefe; rendered and tabbed there and on Platform, e87dae1). Test pins move to 7c73a03.
- FR-1 closed: guide.css focus rule now body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible (Elbow ed787ad's shape, rendered and tabbed there); a new test fails on a562e34's page-wide rule.
- MD-R2 closed: tests/guide.test.mjs walks every stylesheet under site/ except family/, api/ and vendor/.
- Note MT-N1 (no action): the FR-1 test splits selectors on every comma, including inside :is(), and accepts any piece naming main, .study or .guide-notes; it passes the right rule and fails the old one, but would accept body:has(main) :focus-visible (Simulation's 30b1cf7 shows a stricter check).

## Result
Final for code review: 9ffc930..2b7a026 passes. A rebase onto a newer dev that leaves this diff unchanged keeps the pass (send the new base; I confirm by diff). Merge also needs cl-8.security.
