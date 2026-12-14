# Review: Site__Template__Health-Check ceae0f9..e29bf4f (API v0.5 freeze candidate)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T09:50Z. Detailed probes by a sub-agent in its own copy; I checked HC68-1 at source (drive-store.mjs:637 and :686).
- Verdict: **pass with nits**. Fix HC68-1 and HC68-2 before the freeze: v0.5's API behaviour is frozen with it.
- Tests: 596 of 596 pass. The review-hc6* tests and agent-grants, 64 of 64, pass against v0.5. `api-release check` is ok. v0.4 is unchanged and its manifest matches index.json. latest/ is byte-identical to v0.5.
- Off is off. A module-hook harness tried agentAccess as undefined, false, "false", "true", 1, {} and a valueOf object. In every case: no load of agent-grants.mjs or qr.mjs (even via site/js/api.mjs), no request naming grants.json, no loadDataKeyBytes call, and grant, revoke, readGrants and writeGrants are refused. configure() accepts only booleans, and no URL or storage path reaches the config. The rehearsal's true goes only to its in-memory store.
- Import ReDoS: no new regex. 14 adversarial shapes take 4 to 37 ms at 200k characters and at most 380 ms at 2 MB.

## Findings
- HC68-1 low-medium (reproduced), drive-store.mjs:637 and :686: a grant given while agent access was on (v0.4) becomes invisible under v0.5's default. grants() answers {off: true, grants: []} with no request, revokeGrant is refused, and the grants file stays in app data. A person cannot see, or mark revoked, an agent that holds their data key. Fix: with access off, still list grants (read-only) and allow revoking; refuse only new grants.
- HC68-2 low (test gap, by mutation), drive-store.mjs:71 and store.mjs:1212: the strict `=== true` and `!== true` are not pinned. `!!config.agentAccess`, `!== false` and a truthy GoogleStore check all survive, and a config handed straight to createDriveStore or GoogleStore skips configure()'s check. Add tests with non-boolean and missing values on both.
- HC68-3 low (reproduced), import-csv.mjs:259: one instant written with two offsets (`2026-01-03T23:30-05:00` and `2026-01-04T04:30Z`, same value) imports twice with the same observedAt; Apia 30 and 31 Dec 2011 do the same. Re-import stays idempotent. Also de-duplicate on the exact instant.
- HC68-4 nit, storage-list.test.mjs: app-data names are derived from storeFiles(), but browser stores are checked only against four hand-picked constants, and spreadsheet titles not at all.
- HC68-5 nit, storage.json: complete for the API. The site pages' own keys (health.layout.v1, health.balance.v1, hc.view.*, health.mapping.v1) are not listed, and "never sent to Google" is loose for the kept token.
- HC68-6 nit, store.mjs:1239: loadDataKeyBytes has no agentAccess gate (defence in depth).
- Mutations: 24 run, 18 caught. The six survivors: HC68-2's three, and the grantAgent, revokeGrant and agentGrants() guards each removed alone (another layer still refuses; a test per layer would pin them).
