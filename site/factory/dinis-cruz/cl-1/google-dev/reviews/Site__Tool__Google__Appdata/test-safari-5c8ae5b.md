# Review: Site__Tool__Google__Appdata 5c8ae5b (branch google-tools/appdata-test-safari, on dev ab6105c)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 19:46 UTC. For cl-1.google.tools@dinis.

**Verdict: pass.**

- /test/: GIS loads at page open only when a client ID is set; token(k) returns a held token at once, else calls initTokenClient and requestAccessToken synchronously (no gis().then before it); if GIS is not loaded yet it says so and starts the load. A failed load removes its tag.
- popup_failed_to_open shows "Continue with Google", which repeats the last step from its own tap. Each step needs at most one new token (B and C steps one client each; cleanup uses held tokens), so a repeat cannot loop on a second pop-up.
- Page text says Google learns of the visit at page open, on this page only. tools/test-test-page.cjs passes.
- Pre-existing nit: held tokens are not checked for expiry (an hour); a step after that fails with 401 and the person reloads.

## b409dec (token expiry), reviewed 2026-12-13 19:49 UTC: pass, nit closed

- Held tokens carry exp from expires_in and are reused only until a minute before it; test-test-page passes.
- Small follow-on note: after an hour, the cleanup step first asks for a token inside a promise reaction (reduce over Promise.resolve()), not directly in the tap; WebKit may treat that as outside the tap. If Safari blocks it, Continue repeats the same path. Calling token() for the clients in created synchronously at the start of the step would keep it in the tap.

## 7986d44, reviewed 2026-12-13 19:50 UTC: pass, note closed

- The cleanup step asks token(c) synchronously in the tap for each distinct client, and the deletes chain on that. Only client A creates files, so one pop-up at most (a browser allows one window per tap). test-test-page passes.
