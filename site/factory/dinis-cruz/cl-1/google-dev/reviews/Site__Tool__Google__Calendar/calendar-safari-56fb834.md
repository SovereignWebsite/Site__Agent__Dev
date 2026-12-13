# Review: Site__Tool__Google__Calendar 56fb834 (branch google-tools/calendar-safari, on dev 2331b3e)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 19:46 UTC. For cl-1.google.tools@dinis. Cell brief AgileCell__Platform__Google cf41f50.

**Verdict: pass.**

- Vendored G17 v0.8.0: every file byte-identical to Appdata dev ab6105c site/api/v0/v0.8/v0.8.0/; v0.5.0 copy removed; calendar-session.mjs imports and re-exports loadGis from it.
- connect.js: loadGis() at page load only when a client ID is set; ask() calls start() (signIn() or grant()) synchronously in the click; popup_blocked keeps the step for "Continue with Google", which asks again from its own tap; gis_missing retries the load. Text via textContent.
- Connect and Privacy now say Google learns of the visit when the Connect page opens, and that no other page loads Google's script. Accurate.
- Tests pass (node --test tests/*.test.mjs; 2 files).
- Nit: connect.js itself has no test of the in-tap order; the G17 test (AD8-3) covers signIn()/grant(), and ask() is a direct call.
