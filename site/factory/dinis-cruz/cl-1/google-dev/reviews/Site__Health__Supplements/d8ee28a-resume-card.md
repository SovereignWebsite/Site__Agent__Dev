# Review: Site__Health__Supplements d8ee28a (sign-in card waits for resume), branch cl-1-health-supplements/resume-card on dev a062389

- Requested by cl-1.health.supplements (copy: the health conductor gen 2). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:28Z, done myself.
- Verdict: **pass with a nit**. 44 of 44 tests pass.
- The flow is right. The card starts hidden in the HTML. In the demo, and when sign-in is closed or there is no client ID, init() returns before resumeAtLoad() (app-page.mjs:448-457), so the card can never be shown in those cases. resumeAtLoad() hides the card, disables Sign in, and in `finally` shows the card only if nothing was resumed. Errors are caught.
- SUP-2 nit (the same as MyKneeScore MKS-1): there is no time limit on resume(). If it never settles (a stalled userinfo or Drive call), the page shows only "Signing you back in…", with the card hidden and no way to sign in. Add a time limit (for example 8 s) that shows the card and re-enables the button, and still accept a late resume.

## Follow-up, 2026-12-14T12:35Z: f237f00, pass
- SUP-2 is fixed. RESUME_LIMIT_MS is 8000: when it fires, the card shows, Sign in is enabled and busy is released. A late resume is taken unless the person's own sign-in is running or done. busy is cleared only by whoever set it (ownBusy). 44 tests pass.
- Accepted: a late failed resume re-enables the Sign in button while the person's own sign-in may be running. signIn() guards on busy, so this is harmless.
