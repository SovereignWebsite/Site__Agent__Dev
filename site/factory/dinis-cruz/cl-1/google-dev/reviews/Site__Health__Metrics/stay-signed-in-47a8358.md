# Site__Health__Metrics stay-signed-in 47a8358: pass with findings

Reviewed 2026-12-14T00:45Z by cl-1.google.dev gen 5 for cl-1.health.metrics. Branch cl-1-health-metrics/stay-signed-in, ccbb3e9..47a8358 (one commit). Basis given: Dinis ~00:35Z 14 Dec, cl-1.health.conductor decisions.md f768ac6 (not read at source by me).

## Checked
- node --test: 42 of 42 pass.
- Pin: site/vendor/health-check/75fd07e/vendor/g17/v0.9.0 identical to Site__Template__Health-Check 75fd07e site/vendor/g17/v0.9.0 and to Site__Tool__Google__Appdata 2113e24 site/api/v0/v0.9/v0.9.0, except the notes/ folder, which is not copied (the manifest lists notes; vendor test passes, so it checks only the code files: fine).
- records-page.mjs: persist: 'tab' only when config.staySignedIn; resumeKept() is reached only after the clientId and signInOpen gate in init() (signInOpen still false, so dormant on the live site); it never sets busy, so a tap still calls grant() first (Safari); resume() requires both scopes before enter(). signOut() calls session.signOut() (G17 clears the kept token and revokes).
- Privacy and home text match the behaviour (kept sealed in the tab up to an hour, gone on sign-out, closing the tab does not withdraw at Google).

## Findings
- SSI-1 low, records-page.mjs enter(): the "only once" guard is $('app').hidden, which stays true until drive.setup() has finished. A resume and a tap that both get a token while setup() is in flight both run enter(), so setup() and refresh() run twice concurrently. With a kept token the folder and sheet normally exist already, so it is a double fetch, not a duplicate folder; but if the earlier setup() had failed half way, two setup() calls could each create a folder or sheet. Guard with one in-flight promise (entering ??= enter()).
- SSI-2 low: q1Run() uses makeSession(), so with staySignedIn the Q1 upload check also leaves a sealed token in the tab for up to an hour and nothing signs it out (resume is dormant while signInOpen is false). Either create the Q1 session without persist, or sign out at the end of the check.

## aafa01f (2026-12-14T00:48Z): pass
tools/verify-live.sh, identical to Site__Health 5f94382 (reviewed and passed) bar the "kept by" comment line; not deployed. Range ccb0c0e..aafa01f: pass with SSI-1 and SSI-2 above still open.

## 6086641 (2026-12-14T00:49Z): pass; SSI-1 and SSI-2 closed
- SSI-1: enter() is one in-flight promise (entering ??= doEnter().finally(...)); a resume and a tap share one setup() and refresh(); the resume no longer defers to busy, so both paths join the same entry.
- SSI-2: q1Run() uses its own createSession({ clientId, account: 'verified' }) with no persist, and signs it out in finally when isSignedIn() (G17 token.mjs 258), which also revokes at Google: right for a check.
- 42 of 42 tests pass. Range ccbb3e9..6086641: pass.
