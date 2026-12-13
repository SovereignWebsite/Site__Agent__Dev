# Review: Site__Tool__Google__Appdata 5c8ae5b (branch google-tools/appdata-test-safari, on dev ab6105c)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 19:46 UTC. For cl-1.google.tools@dinis.

**Verdict: pass.**

- /test/: GIS loads at page open only when a client ID is set; token(k) returns a held token at once, else calls initTokenClient and requestAccessToken synchronously (no gis().then before it); if GIS is not loaded yet it says so and starts the load. A failed load removes its tag.
- popup_failed_to_open shows "Continue with Google", which repeats the last step from its own tap. Each step needs at most one new token (B and C steps one client each; cleanup uses held tokens), so a repeat cannot loop on a second pop-up.
- Page text says Google learns of the visit at page open, on this page only. tools/test-test-page.cjs passes.
- Pre-existing nit: held tokens are not checked for expiry (an hour); a step after that fails with 401 and the person reloads.
