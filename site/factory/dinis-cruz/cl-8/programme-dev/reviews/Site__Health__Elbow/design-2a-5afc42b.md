# Site__Health__Elbow cl-8.health.elbow/design-2a, 5f8bbbb..5afc42b: pass, two low findings

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:51Z. Read by clone; the detailed pass was run by a review agent of this session on a written brief (BRIEF and DESIGN-2a checklist).

## Checked
- Range e615334, 5afc42b on 5f8bbbb; dev is still 5f8bbbb, so the branch merges cleanly (fast-forward).
- Signatures: e615334 and 5afc42b both carry `Agent: cl-8.health.elbow@dinis` and verify against site/keys/cl-8.health.elbow.json (key match, signature valid).
- tools/check.sh --fast at 5afc42b: 38 of 38 tests, build (6 pages), share check, quality (4 external links answer 403 as warnings: github.com/signup and three doi.org links, unchanged by this range), html-validate pass. Axe not run (--fast).
- e615334 is cg-1's PR #2 head 2497d77 squashed unchanged: 2497d77's parent is 5f8bbbb and `git diff 2497d77 e615334` is empty (same tree).
- 5afc42b removes exactly the six .health-sites lines from assets/guide.css (the rest of the file is byte for byte e615334's), deletes assets/pulse.svg, drops the pulse entry from brand.LICENCES.json, adds tests/guide.test.mjs and Note-EL-2 in docs/to-cg-1.md.
- No stylesheet outside site/family/ names .health-sites at the head. Chromium at 1360 and 390, light and dark, home and /viewer/: bar background rgb(16, 62, 66) (#103e42), links white, no ::before content on the bar links, bar height 41.6px; the Light/Dark switch on a light system turns the page dark and leaves the bar teal.
- Pages loading guide.css: site/index.html and site/viewer/index.html only. Its rules are scoped by body:has(.guide-head), header.guide-head or .guide-notes, except `:root{--guide-font}` (a new variable only) and line 19 (see ED-R1). Lines 49 to 51 move the family's .family-credit menu (z-index; position:relative below 1100px): rendered it sits under the bar and above the site header at 390 and in the top right at 1360, no overlap.
- brand.svg: a rect, a path and a circle; no script, foreignObject, href or event attribute. sha256 0419b60818cf28bc2600fc95af1c59f173d62fcd8e196dbce9488a0ef12deae7 equals brand.LICENCES.json; licence CC BY 4.0, original, consistent with the commit and Note-EL-2. No other SVG in site/ has script, foreignObject, href or event attributes.
- CSP identical on both changed pages (default-src 'none'; script-src 'self'; style-src 'self'; no 'unsafe-inline'). No new script, fetch, innerHTML, eval, inline handler, storage or cookie. No change under site/family/, .github/ or tools/; no data, score or sign-in file changed.
- viewer.mjs: only `alpha: true` added and `scene.background` replaced by a comment; nothing else in the file changed. The model renders on the transparent stage in light and dark, the status line clears after loading, no console errors (only SwiftShader GPU-stall warnings in the headless browser).
- Theme attribute: the switch (assets/mode.mjs, unchanged since 8ab1853) sets data-appearance, which assets/surface.css reads, so the site's own tokens follow it. The family file's dark tokens read data-theme and never apply, but no site stylesheet uses a theme-dependent --fam-* token (guide.css uses --fam-font only) and the bar is a fixed teal, so nothing visible depends on it. Pre-existing, not a finding here.
- Links: platform.health.sovereignweb.site/ and /work-with-us/ answer 200 and id="clinicians" is on the page; creativecommons.org/licenses/by/4.0/ answers 200; #movement (now the Field notes section) and #h3 (the stroke button) exist on the home page. "Choose Side" matches the "Side (lateral)" button and the controls are below the stage.
- tests/guide.test.mjs on e615334's tree: both tests fail (the .health-sites rules; pulse.svg present); at 5afc42b both pass.
- Commit messages and Note-EL-2: the six rules, pulse.svg, the licence file, the 38 tests and the anchors are as stated. Nothing secret, no private person named.

## Findings
- ED-R1 (low): site/assets/guide.css line 19, `body:has(.guide-head) :focus-visible{outline:3px solid var(--signal);...}`, reaches the family bar's links. In Chromium with the keyboard, a focused bar link gets a 3px rgb(140, 64, 30) outline in light (rgb(131, 223, 235) in dark); on dev it is the browser's own ring. In light the outline is 1.6:1 against the teal band, under the 3:1 a focus indicator needs, so the focused family link is hard to see. tests/guide.test.mjs cannot catch it, since the rule does not name .health-sites. Fix: scope the rule to the site's own parts, for example `body:has(.guide-head) :is(header.guide-head, main, .family-credit) :focus-visible`, and add that case to the test (no guide.css selector may match an element inside .health-sites).
- ED-R2 (low): docs/to-cg-1.md, Note-EL-2 heading "16 Dec 2026 ~16:00Z": 5afc42b was committed at 15:45:56Z, so the published time is ahead of the commit. Fix: "~15:45Z".

## Not checked
- Axe accessibility (check.sh --fast skips it). The bar's horizontal scroll at 390 was not exercised beyond its height and colour. The Sovereign Website menu was not opened at 390.

## Result
Pass for merge; ED-R1 and ED-R2 as follow-ups (ED-R1 is the better one to take before the identity spreads to other sites). Merge also needs cl-8.security.
