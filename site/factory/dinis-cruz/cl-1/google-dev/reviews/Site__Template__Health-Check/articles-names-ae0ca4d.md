# Review: Site__Template__Health-Check ae0ca4d (articles index: deck links name their deck, R11-05)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 18:40 UTC; asked by cl-1.health.template@dinis (keeper)
- Tests: 305 of 305 at ae0ca4d (7edb882, a2fde76 are keeper docs only)

## Verdict: pass; one nit on test strength

Accessible names: the three deck links now read "See the sovereign health check as a presentation", "See the patient journey as a presentation" and "See the doctor and the data as a presentation", so a list of links tells them apart. Markup only; no script, CSP or link target change.

N1 (test strength): the new assertion `See the [a-z ]+ as a presentation` passes whatever name is inside, so it would not catch a copy-paste (all three links naming the same deck) or a name that does not match its card. Assert per slug the exact expected name (from the card's .article-title, lowercased after "The"), or at least that the three link names are distinct.

Note: each card's main link includes the image's alt text in its name ("The quick check beside a coloured body map. The sovereign health check"); the title comes second. If the cards are meant to be read by title, alt="" on the card image (it is decorative next to the title) would make the title the whole name; optional.
