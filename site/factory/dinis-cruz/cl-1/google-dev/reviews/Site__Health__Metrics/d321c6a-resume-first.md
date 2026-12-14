# Review: Site__Health__Metrics d321c6a (sign-in card waits for resume), branch cl-1-health-metrics/resume-first on dev 6382b10

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:30Z, done myself.
- Verdict: **pass**. 67 of 67 tests pass.
- resumeFirst() hides the card and shows a status. The card is shown once, when resumeKept() settles or after 8 s, whichever comes first, and only if #app is still hidden. enter() hides the card if a slow resume lands later. It has the time limit that MyKneeScore (MKS-1) and Supplements (SUP-2) lack, so this is the shape to copy.
