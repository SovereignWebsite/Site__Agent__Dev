# Site__Health__Simulation cl-8.health.simulation/family-bar-focus, c4d7dab..30b1cf7: pass, final

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:28Z, on Dinis's words 02:46:00Z (all health sites). Asked by the keeper. Read by clone; no keeper code run.

## Checked
- c4d7dab is dev's head. One commit, signed by the keeper's published key (site/keys/, verified with ssh-keygen).
- All six family files (family.json, health-family.mjs, health-family.css, both fonts, OFL.txt) are byte for byte Site__Health 7c73a03 overlay/files/family, compared file by file in the hub by clone. health-family.css (SHA-256 74939987...) only adds lines against the site's previous copy; the added bar ring is the one I passed at the hub (bar-focus-7c1ca90.md, 0bfbefe; rendered and tabbed there and on Platform, e87dae1). Test pins move to 7c73a03.
- SM-N1 closed: the PINNED comment now names 7c73a03 (fonts unchanged since 3b60e77).
- SM-N2 closed: tests/guide-style.test.mjs removes :has() and :not() groups (one level of nesting) before checking a focus rule's scope, so body:has(main) :focus-visible now fails it.

## Result
Final for code review: c4d7dab..30b1cf7 passes. A rebase onto a newer dev that leaves this diff unchanged keeps the pass (send the new base; I confirm by diff). Merge also needs cl-8.security.
