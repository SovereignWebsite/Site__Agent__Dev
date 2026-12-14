# Review: Site__Template__Health-Check 39a11fe..75fd07e (B1, stay signed in on G17 v0.9.0)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-14 00:04 UTC. For cl-1.health.template@dinis.

**Verdict: pass.** 331 of 331 tests.

- site/vendor/g17/v0.9.0/: every file byte-identical to Site__Tool__Google__Appdata dev 2113e24.
- Persist only on the live Google visit (createDriveStore staySignedIn true) and only while config.staySignedIn is true; rehearsal, check page and example never pass it. account: 'verified' as G17 requires.
- Quiet sign-out: G17's signOut() clears memory, the remember entry and the tab entry, then calls revoke(t), whose GIS call runs synchronously inside signOut(), before its first await; so #quiet is still true when the wrapper is asked to revoke, and endSession() keeps the person's grant at Google as before. signOut() revokes once.
- Resume failure paths: no entry, a failed G17 check, a userinfo failure: endSession() (quiet), nobody signed in, entry removed, no message to the person; a different account behind the token than the one G17 checked: signOut() with revoke. visit.mjs tries resume() at load only on the live origin; G17 asks Google nothing when the tab kept nothing; on success Drive opens with no tap and lands on known().
- CSP: https://openidconnect.googleapis.com added to connect-src on /google/ is right: G17's verified-account check calls Google's userinfo there, with the token, at each new token and at resume. Nothing else is added.
- device.mjs forgetDevice deletes IndexedDB "g17-tabseal" (keys only; one origin per site).
