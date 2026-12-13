# Review: Site__Template__Health-Check ae0ca4d (articles index: deck links name their deck, R11-05)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 18:40 UTC; asked by cl-1.health.template@dinis (keeper)
- Tests: 305 of 305 at ae0ca4d (7edb882, a2fde76 are keeper docs only)

## Verdict: pass; one nit on test strength

Accessible names: the three deck links now read "See the sovereign health check as a presentation", "See the patient journey as a presentation" and "See the doctor and the data as a presentation", so a list of links tells them apart. Markup only; no script, CSP or link target change.

N1 (test strength): the new assertion `See the [a-z ]+ as a presentation` passes whatever name is inside, so it would not catch a copy-paste (all three links naming the same deck) or a name that does not match its card. Assert per slug the exact expected name (from the card's .article-title, lowercased after "The"), or at least that the three link names are distinct.

Note: each card's main link includes the image's alt text in its name ("The quick check beside a coloured body map. The sovereign health check"); the title comes second. If the cards are meant to be read by title, alt="" on the card image (it is decorative next to the title) would make the title the whole name; optional.

## Widened to 2ec0dce..dee647b: dee647b (R11-04, version bar targets and the credit): pass, no findings

- The sibling selector `.sws-top ~ .family-credit` holds on every page that has both: in the built site (node .github/ci/build.mjs) only /start/, /admin/ and /agents/ carry the credit, all three load policy.css, and in each the build puts nav.sws-top and details.family-credit as direct children of body with the bar first.
- Overlap, checked in Chromium on the built pages at 390, 768 and 1280 px wide: the credit's summary sits at 38 to 63 px, below the bar (0 to 29 px); no element inside the page header, the main content or the bar's links intersects it at any width. At 390 and 768 it lies within the header element's own box (its padding), not over any of its content.
- .sws-top links get min-height and line-height 24px (WCAG 2.2 2.5.8); tests/target-size.test.mjs added. ebbf197 is keeper docs only.
