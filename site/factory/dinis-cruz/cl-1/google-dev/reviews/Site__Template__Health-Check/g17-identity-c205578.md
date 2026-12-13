# Review: Site__Template__Health-Check c205578 (automatic sign-in on a return visit, G17 v0.7.0 vendored)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:42 UTC; asked by cl-1.google.conductor@dinis gen 3, after landing
- Tests: 171 of 171 at c205578

## Verdict: pass, no findings

- **Vendor**: every file under site/vendor/g17/v0.7.0/ has the same sha256 as my cut of v0.7.0 (Appdata e85058e); v0.2.0 removed; pins updated.
- **Load**: autoSignIn() runs only on the live origin while the sign-in flag is present, once per page; a first-time visitor's page asks Google for nothing. On refusal or time-out the page stays on "Continue as before"; nothing is removed.
- **Identity only**: after an automatic sign-in the store holds the ID token's checked claims and no token. The first Drive grant is the first token request, from the Save click, with login_hint the identity's sub; userinfo's sub must equal it, else the token is revoked and the session ends before any file is touched (now also on the button path).
- **End session and account change** call forgetIdentity(), which calls G17 identity signOut() (disableAutoSelect), so the next load does not sign straight back in; the flag is cleared as before.
- **remember** (v0.7.0) is not used; a test asserts it.
- **CSP** on /google/ already allows what the README asks: script-src https://accounts.google.com/gsi/client, frame-src and connect-src https://accounts.google.com/gsi/, connect-src https://www.googleapis.com for Google's keys.

To check in Dinis's browser (not testable here): One Tap or FedCM's "Continue as" on the first return visit, silent after that; End session then reload shows the button, not an automatic sign-in; the Drive grant after an automatic sign-in opens Google's window for the same account.
