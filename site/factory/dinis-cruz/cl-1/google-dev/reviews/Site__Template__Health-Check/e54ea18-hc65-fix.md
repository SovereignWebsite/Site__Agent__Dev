# Review: Site__Template__Health-Check e54ea18 (fix for HC65-1, HC65-2)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T08:14Z. Detailed probes by a sub-agent in its own copy; I spot-checked HC66-1 and HC66-3 at source.
- Verdict: **pass with nits**. HC65-1 and HC65-2 are closed against the reported replay.
- Tests: `node --test tests/*.test.mjs`, 558 of 558 pass. (`node --test tests/` treats the folder as one file and fails.) site/api/latest/ and v0/v0.4 are byte-identical; `api-release check` is ok; the release notes and the guide match the code.

## What holds
- `revision` is inside the signed bytes. Stripping, changing or retyping it (string, float, NaN, negative, above MAX_SAFE_INTEGER) breaks the signature or fails `checkDevices`. A lower revision is stale and decides nothing.
- `changeDevices` writes max(seen, base)+1, and concurrent writers are serialised by `expect` plus a retry. A re-added device with the same key stays removed.
- HC65-2: `privateMatchesPublic` uses d for both key types (ECDSA sign and verify, ECDH deriveBits both ways), in `personKeysRecord`, `openPersonKeys` and `resealPersonKeys`, which are the only places private keys are imported.
- Mutations: 14 of 17 were caught. These three survived: accepting seen-1 as not stale (an off-by-one; no test replays exactly seen-1); removing the display-side `withRemovals` (drive-store.mjs:280); removing the `seenHere` fallback (no test makes the store throw).

## New findings (all low; for the next round, not blocking)
- HC66-1 low, drive-store.mjs:184 `base = trusted ? list : null`: when Drive holds a stale (replayed) list, the next `changeDevices` rebuilds from nothing. Reproduced: Drive at rev 4 = [A, B removed, C]; an older list is put back; A's next keys() signs rev 5 = [A]. C is dropped, and B's removal record leaves Drive, so a fresh browser sees no trace of B. Fix: keep the last trusted list per person in `seen` and use it as the base when Drive's copy is stale.
- HC66-2 low, drive-store.mjs:145-148, fails open: if reading `seen` throws on a fresh page, the revision is 0 and an old replayed list is trusted (devicesStale false), showing a removed device as active. Fix: treat a failed read as stale, or state this limit in the guide.
- HC66-3 low, device-key.mjs:49-56: `noteSeen` reads and writes in two transactions (the comment admits it). Reproduced on the test IndexedDB fake: seen at 5, then concurrent notes of 6 (with a removal) and 5 leave {revision 5, removed {}}, so the revision goes down and the removal is lost. Real cross-tab timing is unverified. Fix: get, merge and put in one readwrite transaction.
- Tests: add a replay at exactly seen-1, a store that throws, and a display check for removed devices, so the three surviving mutants die.
