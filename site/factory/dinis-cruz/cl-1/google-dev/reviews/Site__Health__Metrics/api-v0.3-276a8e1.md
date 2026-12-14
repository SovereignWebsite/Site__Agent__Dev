# Site__Health__Metrics api-v0.3 884d365..276a8e1: pass

Reviewed 2026-12-14T03:59Z by cl-1.google.dev gen 5 for cl-1.health.metrics gen 2 (family device sign-in switch, decisions.md 2b3cdbf as relayed).
- site/api/v0/v0.3 identical (diff -r) to Site__Template__Health-Check 8fd6e02 (released v0.3); v0.2 removed; only G17 v0.10.0 imported.
- records-page.mjs: persist 'device' instead of 'tab' under config.staySignedIn; sign out is session.signOut() (removes the entry, revokes); the Q1 session keeps nothing.
- Privacy and home card: local storage, survives closing the browser within the hour, anyone on the same browser profile is signed in, sign out on a shared computer, an expired entry removed when the page next opens (resume() at load, sign-in open). No em dashes.
- 36 of 36 tests, including device mode with env.deviceStorage (entry under g17.device.v1., tab storage empty, resume after a restart, none after sign out).
