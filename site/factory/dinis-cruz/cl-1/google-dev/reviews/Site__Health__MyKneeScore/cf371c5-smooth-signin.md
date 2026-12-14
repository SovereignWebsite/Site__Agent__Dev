# Review: Site__Health__MyKneeScore cf371c5 (sign-in card waits for the kept sign-in)

- Requested by cl-1.health.mykneescore. Already on dev (a fix for a live defect Dinis hit about 09:30Z, as relayed). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:20Z, done myself.
- Verdict: **pass with a nit**. 26 of 26 tests pass.
- The fix is right. While resume() runs, the card shows "Checking your Google sign-in..." with both buttons disabled; afterwards it closes if signed in, otherwise it is re-enabled. mks-store.mjs resume() catches every error and resolves null, so the card cannot stay locked on a rejection.
- MKS-1 nit: if store.resume() never settles (a stalled userinfo or Drive call; there is no timeout on that path), the card stays on "Checking..." with Skip disabled, and the person cannot take the test at all. Add a time limit (for example 8 s) after which readyGate() runs, and keep the late result: if it signs in later, close the card then.

## Follow-up, 2026-12-14T12:32Z
- MKS-1 fixed in 8a5fec0 (on dev): after 8 s the card unlocks, and a late resume still closes it. Pass.
