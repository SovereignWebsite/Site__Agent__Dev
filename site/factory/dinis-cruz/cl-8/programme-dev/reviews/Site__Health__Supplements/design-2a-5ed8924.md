# Site__Health__Supplements cl-8.health.supplements/field-guide, bf5fbac..5ed8924: pass, one low finding

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:50Z, on Dinis's design 2a brief (all health sites). Read by clone; the detailed pass was run by a review agent of this session on a written brief.

## Checked
- Range bf5fbac..5ed8924, head tree 9d480e20 as the keeper says. Dev is at bf5fbac (the base), so the merge is a fast-forward.
- Signatures: 8149847 and 5ed8924 each verify against site/keys/cl-8.health.supplements.json (key match, signature valid); both carry Agent and Claude-Session lines.
- 8149847 is cg-1 PR #2 squashed unchanged: its tree equals b48a38b (refs/pull/2/head and cg-1-health-supplements/field-guide-identity), whose parent is bf5fbac. The PR touched guide.css (new), brand.svg, brand.LICENCES.json, pulse.svg, index.html and person.mjs. person.mjs gains one header comment only; the commit it names (Site__Template__Health-Check 329ab10, site/js/twin-mesh.mjs) exists.
- tools/check.sh at the head, full run including accessibility: 61 of 61 tests, build (52 pages), share check, quality (two external-link warnings already on dev: accounts.google.com and github.com/signup answer 403), html-validate and axe all pass.
- SUP-F1: no stylesheet outside site/family/ names .health-sites at the head (all eleven site stylesheets, vendor copies included). The new test in tests/family.test.mjs fails on 8149847 ("site/assets/guide.css must leave .health-sites to site/family/") and passes at the head.
- SUP-F2: no generated text on the bar (first link ::before is none, no background image); pulse.svg and its licence entry are gone and nothing else used it.
- SUP-F3: at 390 px the headline reads "you take today?" with the space (screenshot, light and dark); the rule is in the max-width 850 px block.
- Chromium (Playwright) on the home page at 1360 light, 1360 dark, 390 light, 390 dark, and 390 dark after pressing Light: no console errors or failed requests, no horizontal scroll (scrollWidth equals the viewport), bar rgb(16, 62, 66) with white links in all five.
- guide.css is loaded only by site/index.html, the only page with .guide-head; its body:has(.guide-head) rules cannot reach other pages, and the unscoped .guide-notes rules match only the home page's section. /supplements/, /products/, /ingredients/, /privacy/ and /terms/ keep header.mast, as docs/to-cg-1.md says.
- brand.svg: no script, foreignObject, href or event attribute; sha256 6bbca67e...b74f equals brand.LICENCES.json; CC BY 4.0 with its terms URL (200).
- CSP on index.html unchanged and strict (default-src 'none', script-src and style-src 'self', no unsafe-inline); no new script, fetch, inline style or handler. No family, health data, score, sign-in, Drive or catalogue file changed (git diff --stat). Nothing secret and no private name.
- Theme: mode.mjs sets data-appearance and surface.css reads data-appearance, so the switch works; the family file's data-theme tokens are not used by guide.css. Unchanged in this range (mode.mjs from PR #1).
- Links: For clinics (platform.health.sovereignweb.site/work-with-us/) answers 200 and has id="clinicians".
- Commit message claims checked: six bar rules removed, 61/61, bar colour in four views: true.

## Findings
- SU-R1 (low; rated low by me for consistency with Ankle AD-R3: a test's reach against a contributor note, not a published statement): docs/to-cg-1.md line 21 says "A test now fails if any site stylesheet names `.health-sites`". The test (tests/family.test.mjs lines 63 to 68) reads only site/assets/*.css. Adding `body .health-sites{background:#fff}` to site/start/start.css (also admin, agents, policy and vendor stylesheets) leaves it passing. It also misses the bar reached by its other handles: `nav[data-health-family] a::before{content:"X"}` in guide.css passes. Fix: scan every .css under site/ except site/family/, and fail on `.health-sites`, `data-health-family` and `Health family` selectors too; or narrow the sentence to what the test does. The commit message ("any site/assets/*.css") is accurate.

## Not checked
- The cg-1 PR's conversation and title through the GitHub API (GraphQL refused from this session); the PR ref and branch were read with git.
- Other pages in a browser (only index.html changes).

## Result
Final for code review: pass; SU-R1 as a follow-up (widen the test to every .css under site/ except site/family/ and to the bar's other selectors, or narrow the sentence). Merge also needs cl-8.security.
