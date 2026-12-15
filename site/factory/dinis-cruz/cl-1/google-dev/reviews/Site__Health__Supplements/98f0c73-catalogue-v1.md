# Review: Site__Health__Supplements 98f0c73 (public catalogue, increment 1), branch cl-1-health-supplements/catalogue-v1 on dev 942ec2d

- Requested by cl-1.health.supplements (copy: the health conductor). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-15T01:25Z, done myself.
- Verdict: **pass with nits**. 48 of 48 tests pass. The pages are static, with the privacy page's CSP and no script. Every value carries provenance or a stated gap (tested). esc() escapes & < > " and is used on the names written into HTML. The inputs are the site's own committed data, not user input.

## Findings
- SUP-3 low (reproduced), tools/catalogue.mjs:81: the depth rewrite `/(href|src)="\.\.\//g` runs over the generated body too, so the body's own `href="../../data/..."` becomes `../../../data/...` (site/products/boswellia/index.html has both forms). It resolves in a browser only because `..` cannot go above the site root. It breaks when the files are opened from disk or served under a sub-path. Rewrite only the shell's head and nav (before inserting the body), or write body links root-relative.
- SUP-4 nit, catalogue.mjs:79-80: `replace(regex, esc(title))` uses a string replacement, so a `$&` or `$1` in a name would be expanded. Use a function replacement. If the privacy page's title, description or URL text changes, the replacements silently do nothing: the "committed equals generated" test would still pass with wrong titles and canonicals. Assert that each replacement matched exactly once.

## Re-review, 2026-12-15T01:28Z: 2889fa0, pass
- SUP-3 is fixed: both JSON links on site/products/boswellia/ are ../../, with a depth test. SUP-4 is fixed: function replacements with exact match counts, and build() throws on a shell change (tested). frequency and timing are gone from the catalogue JSON. 51 of 51 tests pass.
