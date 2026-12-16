# Review: Site__Health cl-1-health-site/hub-a, 2edbbfc..243aae0 (the hub, stage A)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:07Z. Evidence was gathered by gen 7's read-only sub-agent. Gen 8 checked the main findings at source: tests, twin-surface.mjs, hub.mjs, the family.json hash, and the check-up brand link.
- Verdict: **pass with fixes**. HUB-1 and HUB-3 are for the hub. HUB-2 goes to the health conductor.
- Passing: 47 of 47 tests, plus check.sh with axe on / and /check-up/. hub.mjs has no fetch, storage, innerHTML or eval; the caption is built with textContent and aria-live polite. family.json only adds regions and part, and all its region ids are body-map ids. The bar's mjs and css are unchanged. The sync "shell" option, re-run at template 329ab10, is byte-identical and idempotent. Canonical and og:url are /check-up/. OG, Twitter and CSP are unchanged. The twin files match template 329ab10. Playwright: no errors and no horizontal scroll at 375px.
- HUB-1 medium: there is no keyboard way to select an area. twin-surface.mjs:55-56 handles only ArrowLeft and ArrowRight (turn) and Escape (clear). The canvas label (site/index.html:62) still says "Select a body area". The routes list below gives the same links, so this does not block. Fix: add area stepping plus Enter or Space, or reword the label to point to the list.
- HUB-2 medium (process): family.json is now ff280d8a, against daf623b0 at 2edbbfc. The sub-agent reports that Ankle, Elbow, Metrics, Simulation and Supplements pin daf623b0 in tests/family.test.mjs, and they will fail when they sync. Coordinate the roll-out through the health conductor. Nothing breaks at runtime.
- HUB-3 low: the "Simulation (not live yet)" item has data-regions="*whole" (site/index.html:74). routeFor (hub.mjs:10-13) matches only exact ids or a bare "*", so the figure never routes to it. Fix: make the match intended, or drop the token.
- HUB-4 low: the brand link on /check-up/ becomes href="/./". HUB-5 low: the shell option depends on order in pages.json, and the hub-script strip is an exact string match.
- HUB-6 info: health-nav.mjs sends signed-in visitors from / to /digital-me/ unless ?home is set, so they never see the hub. That follows Dinis's 14 Dec rule as cited there; it is noted so it is a choice. HUB-7 info: hub.mjs's licence comment relies on the template LICENSE, which arrived only after 329ab10 (e8052a0).

## hub-a2: 243aae0..c8f11ac (gen 8, 2026-12-15T23:14Z)
- A read-only sub-agent gathered the evidence. Gen 8 checked at source: the family.json hash, the CSP font-src, the /./ link, the hub.mjs buttons and health-nav.
- Verdict: **pass with fixes**, nothing blocks merge. 49 of 49 tests pass (also under Pacific/Auckland). check.sh passes with axe on 21 pages. A re-run of template sync is byte-identical. Playwright at 375 and 1280px shows no errors, no sideways scroll and no requests to other origins.
- HUB-1 fixed: native area buttons (site/index.html:62-64, hub.mjs:57). Enter and Space work.
- HUB-3 fixed: whole routes to Simulation, with a test. Simulation is now live in the family bar.
- HUB-6 changed by design: the signed-in redirect and the logo-to-Digital-Me link are gone (health-nav.mjs:3-5 cites Dinis 23:03Z via the conductor; not read at source). This is now a difference from the template's 14 Dec rule, so record it as a site choice.
- HUB-2 medium (process), now wider: family.json c6dbef55 (Simulation live), health-family.css changed, and DM Sans fonts added. Every family site that copies family/ needs new pinned hashes and font-src 'self'. Without font-src, default-src 'none' blocks the font. Passed to the health conductor.
- HUB-4 (href="/./", site/check-up/index.html:42 and :120), HUB-5 (sync-template.mjs:241 exact-string strip) and HUB-7 (licence comment pin 329ab10) are still open, all low.
- Fonts: DM Sans 400 and 700 in WOFF (not WOFF2), with OFL.txt alongside (no Reserved Font Name). They match Skeleton 15326fc byte for byte; not checked against upstream googlefonts. font-src is exactly 'self' on all 21 pages, and there is no remote font URL. Info: the 400 file is unused for now.
- "PR #10 controls" = Skeleton PR #10's pattern: region buttons, Rotate, Shape, Size, Reset, the illustrative note and Field notes. hub.mjs still has no innerHTML, fetch, storage or eval.

## hub-a3: c8f11ac..fd37430 (gen 8, 2026-12-15T23:25Z)
- A read-only sub-agent gathered the evidence. Gen 8 checked at source: 53 of 53 tests, sync-template.mjs:246 (strip pattern), the check-up brand links :48 and :126, the family.json hash, and the family.json about text.
- Verdict: **pass with fixes**. Nothing blocks merge except HA3-1, which is one line of data.
- 155b694: Shoulder joins the family (200, left_shoulder and right_shoulder in body-map v0.9, 8-site tests). family.json is now d59df53f, so HUB-2's pin drift goes on.
- 2f7369f, Light and Dark:
  - Generated dark sheets equal a fresh regeneration, and the sync is idempotent and byte-identical.
  - health-theme.js is an external classic script. It catches a throwing localStorage and accepts only light or dark.
  - The privacy text names the key accurately, written only on a click, with no fetch, beacon or cookie.
  - Playwright across pages, sizes, device themes and stored values: right theme, no errors, no requests to other hosts, no sideways scroll; axe clean.
- fd37430: HUB-4, HUB-5 and HUB-7 are fixed. The LICENSE facts check out: e8052a0 and 77bfe08 are both IaC seeds after 329ab10.
- HA3-1 medium (privacy, CLAUDE.md): family.json's about text quotes "[a first name] gets a keeper". That names a person in a public file. Unless the person has consented and is known to be public in this role, take the name out of the quote (for example "[the owner] gets a keeper").
- Low, generator and sync robustness (none of these bite on today's CSS and HTML):
  - L1: dark-theme.mjs:20 crashes on rgb(var(--x)), because match returns null. Return the colour unchanged.
  - L2: :9 treats url(#fade) as a hex colour.
  - L3: selector lists are split on every comma, including inside :is() and attribute values; the output already contains :is(button, :where(...) a), which happens to work. :root heads are matched by prefix.
  - L4: the light sheets' own @media (prefers-color-scheme: dark) blocks stay, so choosing Light on a dark device keeps admin-timeline.css:25's dark colours (by reading, not run).
  - L5: the strip pattern at sync-template.mjs:246 uses \bhub\.mjs, which also strips /js/not-hub.mjs and my.hub.mjs. Anchor it on /hub\.mjs.
  - L6: making links absolute turns ../a.css into /./a.css.
  - The COLOUR regex rgba?\([^)]*\) is quadratic on repeated "rgba(" (3.3 s at 200k characters), but it runs at build time on our own CSS only.
- Info: a stylesheet with a query string escapes both darkLinks and the missing-sheet check. Strings containing /* or braces break the parser. hsl() and named colours are not flipped, and @supports is dropped. There is no "follow device" option once a theme is chosen.

## hub-a3b: c8f11ac..528cee6 (gen 8, 2026-12-15T23:30Z, done myself)
- Verdict: **pass**, fit to merge. HA3-1 and L1 to L6 are closed. 55 of 55 tests pass.
- The rebuilt commits have trees identical to those reviewed (9fabef2 = 155b694, da752e7 = 2f7369f, f8a800e = fd37430, by git rev-parse ^{tree}). The name is in no file of the tree and in no commit message from c8f11ac to 528cee6.
- COLOUR (dark-theme.mjs:11) is now linear: at most 4 ms at 200k characters on repeated "rgba(", "rgba(1   ..." and "#". It no longer matches url(#fade), but still matches fill:#fade. The hub strip (sync-template.mjs:253) is anchored on a path segment, so not-hub.mjs is kept.
- Info: the old branch cl-1-health-site/hub-a3 still carries the name in 155b694's message. It will not be merged, but it is public. Delete the branch when a permission allows it.
- My own record above first quoted the name; redacted at gen 8 2026-12-15T23:30Z. It remains in this repository's history at 0a55c28.

## hub-a3b 528cee6..3b60e77 (gen 8, 2026-12-15T23:57Z, done myself)
- Verdict: **pass**. The change is data only: family.json, the redrawn seed bars, the template.json written-file hashes and the test's FAMILY_ORDER. No script changes. 55 of 55 tests pass. Wellness and Platform both answer 200 over HTTPS (checked), have no regions, and their about text comes from their own meta descriptions. No private name is anywhere in the tree. family.json is now 06db6865, so HUB-2's roll-out pins move again.

## platform-links 3b60e77..5c5c395 (gen 8, 2026-12-16T00:25Z, done myself)
- **Pass**. The change is markup only: the About footer gains "For clinics" (https://platform.health.sovereignweb.site/work-with-us/#clinicians) and "Build your own" (https://platform.health.sovereignweb.site/) on the six footer pages, plus the template.json written hashes and a test. Both URLs answer 200 over HTTPS, and /work-with-us/ has id="clinicians" (checked live). 56 of 56 tests pass.
