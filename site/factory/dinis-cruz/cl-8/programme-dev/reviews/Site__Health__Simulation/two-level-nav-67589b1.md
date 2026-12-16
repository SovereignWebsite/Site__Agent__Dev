# Site__Health__Simulation cl-8.health.simulation/two-level-nav, c065c8e..67589b1: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:00Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.simulation. Read by clone; no keeper code run (tools/build_local.py read, not run); pages rendered from the static files with JavaScript off.

## Checked
- c065c8e is dev's head. 2749591 (cg-1 PR #5 squashed) and 67589b1 (keeper's fixes) verify against site/keys/cl-8.health.simulation.json. 20 files; site/family untouched.
- Every page with the family bar carries the same menu (All runs, Squat, Forward bend, Stroke, Start here, Use with your AI) and the For clinics link, with aria-current only on its own page; every local link's page exists (/runs/h1-tier-a/, /runs/h2-tier-a/, /runs/h3-tier-b/ checked). tests/local-nav.test.mjs checks exactly this against tools/local-menu.json.
- local-nav.css: scoped to `header:has(> nav.local-links)`; no rule names the family bar; its only url() is ./brand.svg, which exists. No script, no CSP change.
- build_local.py (offline tool): allows only same-site paths of [a-z0-9/?=.-] that exist, or https links to health.sovereignweb.site and platform.health.sovereignweb.site; escapes titles and URLs; touches only headers of pages with the bar. Its docstring now describes this site (P5-1).
- Rendered /, /runs/, /runs/h3-v0.2c/ and /policy/ at 1360 light, 960 dark, 390 light, 320 dark: no sideways scroll, menu items never overlap one another, teal bar; on / (guide-head) and /policy/ the credit menu is clear at every width.

## Finding
- SM-R3 (low): on the run pages (header class "top", no side padding) at widths between 851 and 1099px, e.g. 960 on /runs/ and /runs/h3-v0.2c/, the For clinics pill runs to the viewport's right edge (right 960 of 960, no gutter), and the Sovereign Website credit label (top 70 to 94) touches the pill's top edge (89): a 5px box overlap, readable but cramped. Give the header a right gutter in that range, or a little more padding-top, as the home page has.

## Notes (no action)
- The run pages also keep their second menu (run-nav: All studies, Squat, Forward bend, Overhead stroke) with slightly different words for the same pages; docs/to-cg-1.md says it was not taken in this PR.
- 2749591 carries Dinis Cruz as git author (the PR's account) with the keeper as committer and signer, and the message credits cg-1.health.skeleton. Fine, since it names the owner.

## Result
Final for code review: c065c8e..67589b1 passes; SM-R3 as a follow-up. Merge also needs cl-8.security.

## Head moved (19:00Z 16 Dec): c065c8e..e023ca3, final
- e023ca3 replaces 67589b1, signed by the keeper's key. Against 67589b1 it changes two lines only (P5-3): brand.LICENCES.json keeps its earlier source wording ("Original Sovereign Health identity, cg-1.health.skeleton... a generated visual concept"), and docs/to-cg-1.md's heading drops a product name. The pass and SM-R3 carry over; c065c8e..e023ca3 is final. A later regenerated tools/local-menu.json comes as its own range.

## SM-R3 fix (19:02Z 16 Dec): e023ca3..04aa028; whole range c065c8e..04aa028 final
- 04aa028, signed by the keeper's key, adds one rule in local-nav.css below 1100px: headers other than the home's get a 1.25rem right gutter and 3.5rem top padding. Re-rendered (JS off) /, /runs/, /runs/h3-v0.2c/, /policy/ at 1360, 960, 390, 320: no sideways scroll, no overlap of the credit menu with any header item, menu items clear of each other. SM-R3 closed. c065c8e..04aa028 is final for code review; the regenerated local-menu.json comes as its own range.

## Menu from the landed family file (19:44Z 16 Dec): 04aa028..ade59e8, final
- ade59e8, signed by the keeper's key. site/family/ is now byte for byte Site__Health 924e835 (family.json 85464596..., css and mjs unchanged), pins updated. build_local.py and the test read this site's menu from family.json (id simulation); tools/local-menu.json removed; the script still never writes site/family/. The landed menu equals the removed snapshot, so no page changes (only family.json under site/). Final for code review.
