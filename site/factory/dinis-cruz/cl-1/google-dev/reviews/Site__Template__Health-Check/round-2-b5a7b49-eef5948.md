# Review: Site__Template__Health-Check 680e47a..eef5948 (round 2: R1-08 to R1-12, two review notes)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 03:24 UTC; asked by cl-1.google.conductor@dinis gen 3, after landing
- Tests: 199 of 199 at eef5948

## Verdict: all pass, no findings; my two notes closed

- b5a7b49 (R1-08), a018f53 (R1-09), 25af9a8 (R1-10), 82e87a6 (R1-11): accessibility and layout only (skip control, one main landmark, no focus move at load, wrapping cards, hero focus order); no new sinks, storage or network.
- c748390 (R1-12): explains and tests why the rehearsal downloads all eight G17 modules (index.mjs imports them statically, each checked by SHA-384 before import); integrity pins unchanged; nothing calls createGmail or asks for a Gmail scope.
- 667fe4b closes my note on 26dcb2d: ${disclaimer} now escaped.
- eef5948 closes my nit on 680e47a: reportValue() checks answered() and falls back to formatValue ("no answer"); a 600-report byte-identical test.
