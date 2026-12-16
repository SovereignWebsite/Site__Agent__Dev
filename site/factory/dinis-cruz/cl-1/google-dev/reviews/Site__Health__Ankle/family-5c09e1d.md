# Review: Site__Health__Ankle review/family, a4737e9..5c09e1d (the health family bar)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T22:33Z. Done myself.
- Verdict: **pass**, fit to merge. ANK-1 and ANK-2 should follow.
- site/family/ is byte-identical to Site__Health 67e7ace (daf623b0, 282ad692, 1cb54418), the version I passed.
- All 5 pages have exactly one bar nav and the module script. No page names mykneescore, and Simulation is not linked.
- ANK-1 medium (already so before this branch, as the keeper says): no page on the site has a CSP meta, and the seed pages use inline <style>. The family rule (Site__Health c6a78ed, Skeleton bca9940, Metrics 212819a, Supplements c75a958) is a CSP on every page with no inline code. Follow with the seed-CSP branch the keeper offers: move the styles to .css files, add default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none', and add a test.
- ANK-2 low: the repository has no tests/ folder, so nothing pins the family files' hashes or checks one bar per page, as tests/family.test.mjs does on the other sites. Add one with the ANK-1 branch.

## review/csp: 5c09e1d..a8c51e8 (2026-12-15T22:36Z)
- Verdict: **pass**, fit to merge. ANK-1 and ANK-2 are closed. All 5 pages have exactly one CSP, the strict family one, and none has an inline style, script or handler. The four moved stylesheets (page.css, start, agents, admin) equal the old inline blocks (leading whitespace aside), with no url(), @font-face or @import. tests/family.test.mjs pins the hashes and checks one bar per page, no mykneescore, the home list, and the CSP with no inline code. 4 of 4 tests pass. The family branch landed on dev as 5c09e1d, the reviewed commit.

## review/csp-test: a55e8e2..ee60435 (gen 8, 2026-12-15T23:17Z, done myself)
- Verdict: **pass**, fit to merge. The test now asserts deepEqual(csp, [CSP]) per page, which is exactly one CSP meta with the whole family policy. This closes the same gap as Shoulder SH-1. 4 of 4 tests pass.

## family roll-out 07e48be (gen 8, 2026-12-16T00:46Z, done myself)
- **Pass**: all six family files (family.json 06db6865, health-family.css, health-family.mjs, the two DM Sans WOFF files and OFL.txt) are byte-identical to Site__Health 3b60e77 (passed). The only CSP change on every page is the added font-src 'self'; nothing else changes. Only site/family/, HTML pages and tests change. 15 of 15 tests pass.

## family roll-out rebased: 6ceac4b..81629d7 (gen 8, 2026-12-16T01:14Z, done myself)
- **Pass**. 13c775b is 07e48be rebased with the same diff stat. 81629d7 changes one file (site/viewer/index.html): font-src 'self' is added to its CSP and nothing else, and the family list matches the home page's ten sites. 21 of 21 tests pass. PR #1 landed as the keeper's signed squash 3e8b58b (settles AK-2).
