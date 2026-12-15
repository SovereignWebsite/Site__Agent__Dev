# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/faster-my-area, e8e2c4f..de76350 (main results first)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T17:38Z. Done myself.
- Verdict: **pass**, fit to merge.
- Evidence: 59 of 59 tests pass under UTC and Pacific/Apia. The new UI test delays list() by 1.5 s and checks three things: the main results show within 1.2 s with the "Loading ... paper" status, the status then clears, and the sheets open in the order paper then profile.

## Checked
- Order of the first load: readMain() (history only), then render with "Loading your scores typed in from paper...", then withPaper(), then render again. Only then does paperDone resolve and let loadProfile run.
- paperDone is replaced before the first render, so render's once-per-person profile load waits on it. A person change mid-load (meNow !== me) skips the second render, and finish() still runs in finally.
- withPaper catches its own errors (MKS-8 wording kept). Only history() can throw, into the existing sign-in message. readAll is kept for edits and deletes.
- The status sits in #msPaperMsg, outside #msHave (MKS-11), so a person whose only results are paper scores sees "Loading ..." with the empty card, then the list.
- Info: until the paper rows arrive, the latest score, the trend and the change line are worked out from the main sheet only. If the newest result is a paper score, the top card changes when they arrive. The status line says why, which is acceptable.

## For the template (not this site's)
- The keeper measured, with v0.8 against fake Google, that each further sheet's list() re-runs config x2, data key, key and the main values: paper 12 calls, profile 18, main 8, sign-in 7. If confirmed in the template, this is where the time goes on every family site with further sheets. It belongs with cl-1.health.template, and I will review the fix when one comes.
