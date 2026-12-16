# Site__Health__Metrics cl-8.health.metrics/field-guide, 2ae0f4d..76aebff: pass, two low findings

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:52Z, on Dinis's words 02:46:00Z (all health sites). Branch of cl-8.health.metrics. Read by clone; the detailed pass was run by a review agent of this session on a written brief.

## Checked
- Fast-forward on dev 2ae0f4d; merges cleanly. 876226c (cg-1 PR #2 squashed) has the same tree as 467ad77, the head of cg-1-health-metrics/field-guide-identity and of refs/pull/2/head, whose parent is 2ae0f4d. 876226c and 76aebff both verify against site/keys/cl-8.health.metrics.json.
- Full tools/check.sh at 76aebff: 76 of 76 tests in UTC and again in Pacific/Apia, build (8 pages), share check, quality, html-validate and axe pass.
- tests/guide.test.mjs fails 3 of 3 on 876226c (guide.css names .health-sites; brand.LICENCES.json still has the pulse.svg block; "clinic" in index.html) and passes at the head.
- F1, F2: no stylesheet outside site/family/ names .health-sites; no generated text on the bar; pulse.svg and its licence block are gone, nothing refers to them. F3: no clinic link; site/privacy/ says the site shares nothing with anyone, including doctors (the page has no "phase one" wording, the commit message's paraphrase; the substance holds). F4: the bar-chart mark stays in the masthead; brand.svg is only the favicon. F5: the one switcher sits under the sign-in text, in the same place as on 2ae0f4d.
- guide.css loads only on site/index.html; its body:has(.guide-head) rules need the home page's header class, so no other page is reached.
- brand.svg holds only rect, path and circle (no script, foreignObject, href or event attribute); sha256 5a1302a2...2893648 equals brand.LICENCES.json; CC BY 4.0 terms link answers 200.
- CSP line on index.html unchanged; no new script or fetch; no family, CI, sign-in, Drive or records file changed. person.mjs gains one comment line only; SovereignWebsite/Site__Template__Health-Check 329ab1021bc86373b9289c8c06ad4bca0710b81d has site/js/twin-mesh.mjs.
- Field notes are true to the records page: List and Timeline buttons; each record shows its date and file name. The /privacy/ link exists.
- Theme: mode.mjs sets data-appearance and surface.css reads data-appearance, so the switch works (light to dark and back, checked in Chromium). The family file reads data-theme, but its only visible part here, the bar, is a fixed teal, so nothing shows the mismatch; it predates this range.
- Chromium at 1360 light and 390 dark, and with the switch clicked each way: bar rgb(16, 62, 66) with white links, no ::before text, no horizontal scroll, no console errors.
- Nothing secret; no private person named.

## Findings
- MD-R1 (low): site/assets/guide.css line 17, body:has(.guide-head) :focus-visible, reaches the family bar's links and the skip link. In light mode their focus outline becomes #8c401e on the teal bar, 1.6:1 (2.0:1 before, from the vendored visit.css). The bar's underline on focus remains, so focus stays visible. Fix: scope it to header.guide-head and main.
- MD-R2 (low): tests/guide.test.mjs test 1 reads only site/assets/*.css and bans only the literal ".health-sites", while the commit message says "no site stylesheet names .health-sites". It misses site/admin, agents, policy and start stylesheets, a [data-health-family] or nav[aria-label="Health family"] selector, and broad rules such as the one in MD-R1. Widen it (the hub's b52b7df test is a model) or narrow the claim.

## Not checked
- PR #2's metadata through the GitHub API; the cg-1 identity named in the message (467ad77's author field reads Dinis Cruz).
- Pages other than the home page in Chromium (only the home page changed).

## Result
Final for code review: pass; MD-R1 and MD-R2 as follow-ups. Merge also needs cl-8.security.
