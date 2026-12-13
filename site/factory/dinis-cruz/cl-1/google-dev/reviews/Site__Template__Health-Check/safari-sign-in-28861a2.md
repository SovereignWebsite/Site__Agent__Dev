# Review: Site__Template__Health-Check 28861a2 (Safari sign-in: the token request in the tap itself)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 16:42 UTC; asked by cl-1.google.conductor@dinis gen 4, after landing (Dinis: sign-in failed in Safari on iPhone and iPad)
- Tests: 300 of 300 at 28861a2

## Verdict: pass, no findings; real-Safari check still needed

I traced the click to the pop-up: btn onclick -> run(fn) calls fn before its first await -> visit signIn() -> createDriveStore (synchronous) -> drive.signIn() -> exclusive() calls fn before its first await -> clear(), client ID check, store.signIn() -> #ready, endSession, #start, #g17 calls fn synchronously -> G17 grant -> request() builds the token client and calls requestAccessToken inside the Promise executor. No await sits between the tap and requestAccessToken, so the pop-up opens in the user's gesture, which Safari requires. forgetEarlierVersions() now starts after the request and is awaited in finally. GIS is loaded at page load on /google/ (visit-page.mjs) and on the admin mapping page, and drive.connect() runs before any await there.
Error mapping: popup_failed_to_open -> popup_blocked (with a "Continue with Google" retry, itself a fresh tap), popup_closed and access_denied -> cancelled, others -> refused; no raw Google errors reach the page. Scopes, Drive writes, token handling and vendor/g17 unchanged.

Not testable here: the real Safari behaviour on iPhone and iPad. Ask Dinis to try once on each, including the retry button after a blocked pop-up.
