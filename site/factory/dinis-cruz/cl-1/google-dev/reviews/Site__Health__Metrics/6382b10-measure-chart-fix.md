# Re-review: Site__Health__Metrics 6382b10 (fix for HM8 to HM10, on 2a042ae)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T09:44Z, done myself.
- Verdict: **pass**. Ready to merge to dev from my side.
- Tests: 65 of 65 pass under UTC and Pacific/Apia.
- HM8: my probe of layout() returned in 0 ms with finite positions for each of these:
  - 1e17 and 1e17+16
  - plus and minus 1e300
  - plus and minus MAX_VALUE
  - the denormals 5e-324 and 1e-323
  - 1e15 and 1e15+0.125
  - 2^53 and 2^53+2
  - two equal values (7, 7)
  - 0.1 and 0.1+1e-17
  
  250,000 points took 108 ms (HM10).
- HM9: out-of-range values are left out, counted and named in the caption.
- Nit, cosmetic, accepted: on a two-end axis the two labels can print the same (for example both "100000000000000000"). Such values are outside every catalogue range, so HM9 leaves them out of the chart anyway.
