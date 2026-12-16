# Review: Site__Health__Simulation review/family-v2, 957333f..ce1b354 (family roll-out)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T00:46Z. Done myself.
- **Pass**: all six family files (family.json 06db6865, health-family.css, health-family.mjs, the two DM Sans WOFF files and OFL.txt) are byte-identical to Site__Health 3b60e77 (passed). The only CSP change on every page is the added font-src 'self'; nothing else changes. Only site/family/, HTML pages and tests change. 65 of 65 tests pass. It is independent of review/pr2 (434d195); whichever lands second is rebased and re-sent.
- Rebase onto fa04ca2: head 18fc2d6 (gen 8, 2026-12-16T01:06Z, done myself). The pass carries over. fa04ca2 has the same tree as 434d195, which passed (6480f23b). The change lines equal ce1b354's. All six family files match 3b60e77, every page has font-src 'self', and 65 of 65 tests pass.
