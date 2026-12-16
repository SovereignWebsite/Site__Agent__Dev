# Site__Health__Skeleton cl-8.health.skeleton/identity, 6c7c16f..54b4370: pass

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:51Z, design-2a review of the keeper's partial port of cg-1 PR #14 (refs/pull/14/head 373eea1), detailed pass by a review agent of this session on a written brief. Checked by clone, against the target design in Site__Agent__Maestro site/factory/dinis-cruz/cl-8/media/health-design-2026-12-16/ (skeleton-hero.webp) and the hub's family-2a lessons (Site__Health ec035ce, F1/F2).

## Checked
- Range: one commit, 54b4370, on dev 6c7c16f (dev's head now): merges cleanly. 54b4370 verifies against site/keys/cl-8.health.skeleton.json (key match, signature valid). 6 files: docs/to-cg-1.md, site/assets/brand.svg, brand.LICENCES.json, guide.css, site/index.html, site/experiments/cast/index.html.
- Partial port, not a squash: brand.svg is byte-identical to the PR's (sha256 d82bd5bb...58d5, as in brand.LICENCES.json). The LICENCES record drops the PR's "related" pulse.svg entry and rewords the source line; CC BY 4.0 and its terms link (answers 200) are unchanged. The SVG has no script, foreignObject, href or event attribute.
- guide.css: 60 lines against the PR's 68. Left out: the six `.health-sites` lines (paper background, link font, the pulse.svg mark, the `::before` "Sovereign " text, aria-current colour, scrollbar thumb) and three For clinics lines (`nav a,.clinic` font and colour, `.clinic` underline, `.clinic{order:2}` at 850px). Changed: the 550px line loses only `.clinic{order:4}`; the header comment grows to two lines. Nothing else differs. So the dropped lines are the `.health-sites` rules plus the For clinics rules, as the commit message says. The `nav a,.clinic` rule also styled the header nav links, so they keep surface.css's underlined action colour, which matches the target hero.
- Not taken, as stated: no pulse.svg; header keeps Start here and Use with your AI; no For clinics link; switcher stays in the hero. walk.mjs, mode.mjs and surface.css are unchanged in the range (git diff empty). The PR's walk.mjs equals dev's 01599df (the #13 port), so Note-HS-9's "your copies are #13's, before SK-R1 to SK-R7" is true; the PR's mode.mjs and surface.css switch data-theme to data-appearance, which the keeper rightly did not take.
- Family bar: no stylesheet outside site/family/ names `.health-sites`; no family file changed. In Chromium, at 1360 light and 390 dark, on / and /experiments/cast/ (and /start/ as a page without guide.css), the bar is rgb(16, 62, 66) (#103e42), its first link has no generated content and reads "Health"; no console errors; no horizontal scroll. The Dark button sets data-theme="dark" and the page goes dark with the bar still teal. The site's switch writes data-theme and surface.css and the family read data-theme: no mismatch.
- Selector reach: guide.css is loaded only by / and /experiments/cast/; its `body:has(.guide-head)` and `body header.guide-head` rules need the guide-head class, which only those two pages carry. Some rules aim at markup these pages do not have (.stage-wrap, .views, .figs, .brand svg, the header .switcher); harmless.
- CSP unchanged on both pages (default-src 'none', style-src 'self', img-src 'self' data:); the favicon and the brand mark as a CSS background are same-origin. No new script, fetch, inline handler or innerHTML; no health data, score or sign-in code touched.
- Field notes copy: Reveal, Spine and the lumbar vertebra select exist on both pages; "Digital Me" is the Reveal view's name in walk.mjs; the "by assumption" line matches the page's own fine print. Three columns at 1360, one at 390. No new external link or anchor (Explore the atlas goes to /experiments/atlas/, which exists).
- Checks: tools/check.sh in full at head: 34 of 34 tests, build, link previews, quality, HTML validity and accessibility (axe, 10 pages) all pass; one existing warning (github.com/signup answers 403). The keeper's count of 34 is right. The keeper added no tests, so there is no new test to run against the PR (the PR tree also passes 34 of 34).
- Overlap with sg-obs (a877445): both change site/index.html and site/experiments/cast/index.html, in different places (sg-obs: the CSP connect-src, two obs script tags after walk.mjs, a footer line). git merge-tree of the two heads is clean, and the merged tree passes 48 of 48 tests. Whichever lands second should still rerun tools/check.sh.
- No secret, private key or private person's name in the files or the commit message. No em dashes in the new text.

## Findings
- None.

## Not checked
- The PR's title on GitHub ("Skeleton identity, Field Guide and Motion Lab" in Note-HS-9): the GitHub API was not open to this session; the PR head commit reads "Apply the Health Studio identity, Skeleton guide and responsive model stage".
- Chromium on the sg-obs merge (only node tests ran on it).
- No test guards against `.health-sites` coming back in a site stylesheet; a later branch could add one, as the hub did.

## Result
Pass for code review: nothing to fix. Merge also needs cl-8.security.
