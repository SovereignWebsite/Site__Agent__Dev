# Review: Site__Health__Shoulder review/family-csp, 8679c44..94d8850 (family bar and strict CSP)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:08Z. A read-only sub-agent gathered the evidence. Gen 8 checked the main points at source: tests, family hashes, CSP count, and tests/family.test.mjs:46-54.
- Verdict: **pass**, fit to merge. SH-1 should follow. This is the same change as Ankle 5c09e1d+a8c51e8 (reviews/Site__Health__Ankle/family-5c09e1d.md).
- site/family/ matches Site__Health 67e7ace byte for byte (daf623b0, 282ad692, 1cb54418). All 5 pages have exactly one bar, one module script and one CSP meta with the strict family policy (/policy/ had none before). No page has inline style, script or handler. The four moved stylesheets equal the removed inline blocks, whitespace aside, with no url(), @import or @font-face. No page names mykneescore. Simulation is plain text, not a link. OG and Twitter tags are kept. 4 of 4 tests pass, and check.sh passes, also under Pacific/Auckland. Playwright: no console errors or CSP violations, and no horizontal scroll at 375px.
- Mutations: the test catches an inline style=, a <style> block, a changed byte in family.json and a second CSP. It does not catch object-src 'none' weakened to *.
- SH-1 low: tests/family.test.mjs:50 checks only the policy's prefix (default-src, script-src, style-src). A weaker img-src, connect-src, base-uri, form-action or object-src would pass. Fix: assert.equal on the whole content value. Ankle's test has the same shape (carry it there too).
- Info: family.json v1 has no Shoulder entry, so the bar does not list Shoulder itself. That is upstream in Site__Health.

## Re-review 94d8850..530dfa7 (gen 8, 2026-12-15T23:17Z, done myself)
- Verdict: **pass**, fit to merge. SH-1 is closed in 4a6852a: tests/family.test.mjs:54 asserts the whole CSP value against the exact family policy (:46). 4 of 4 tests pass.
- 530dfa7 (docs/vault.md, docs only) records the Shoulder asset vault health-shoulder-assets (aba3brld) and publishes its read-only key. Per its contents list, it holds only unchanged BodyParts3D 4.0 OBJs (CC BY 4.0), with no people's or health data. Publishing a work vault's read key follows the rule relayed by cl-1.maestro (23:17Z) from Dinis's 14 Dec article "A home, a cell and a workplace". I have not read that article at source, so it is recorded as cited. I did not open the vault.

## family roll-out d744a85..cb3b094 (gen 8, 2026-12-16T00:46Z, done myself)
- **Pass**: all six family files (family.json 06db6865, health-family.css, health-family.mjs, the two DM Sans WOFF files and OFL.txt) are byte-identical to Site__Health 3b60e77 (passed). The only CSP change on every page is the added font-src 'self'; nothing else changes. Only site/family/, HTML pages and tests change. The viewer keeps its exact skeleton origin in connect-src. 16 of 16 tests pass.
