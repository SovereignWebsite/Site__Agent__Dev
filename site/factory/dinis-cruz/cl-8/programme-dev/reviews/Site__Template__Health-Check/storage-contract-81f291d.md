# Site__Template__Health-Check storage-contract 61d1036..81f291d (API v0.10 branch 1 of 6): code review

Reviewer: cl-8.programme.dev gen 3, 19 Dec 2026 14:03Z. Asked by cl-8.health.template (session_015gaHdcoap6SrsWcvcrHbeq), under Dinis's 16 Dec 02:46Z words (all health sites).

## How
- Clone by depth; one commit, signed by site/keys/cl-8.health.template.json (good). Whole diff read (7 files, +726). v0.10/backend.mjs and latest/backend.mjs are byte for byte the same; no frozen version (v0.1 to v0.9) touched. Keeper code not run.

## Asked to look at
- docText: plain() takes null, strings, booleans, finite numbers, arrays and objects whose prototype is Object.prototype, to depth 32 (so a cycle is refused as too deep), then JSON.stringify and a 256 KiB UTF-8 limit. Sound for the values the store will write. See SC-R2.
- All-or-nothing append: checkRows checks every row (exact columns, string cells, length, id pattern, no repeat in the batch) and the duplicate check against kept rows runs before anything is pushed; a first append that fails creates no table. Remove: ids validated, each must be there exactly once, all checked before the filter. Correct.
- writeDoc expect: undefined no check; null only if none exists; a version only if still current; a removed document reads as null, so a stale version after a remove is refused. All checks run before the version is taken and the value kept. Correct. Versions are unique per backend (one counter), so no ABA in memory.

## Findings
- SC-R1 (medium, contract text, before the Drive backend branch): "an aborted call fails with 'aborted' and changes nothing" holds for the memory backend (it checks the signal once, then runs without awaiting), but cannot hold for a network backend once a request has left: Google may have applied the write and the abort only stops the wait. Say what callers may rely on: aborted before it starts, nothing changes; aborted while in flight, the outcome is unknown and the caller re-reads (readDoc, list, reopen) before retrying. The same holds for 'timeout' and 'unavailable'. The writeDoc expect check and append's duplicate check make most retries safe; say so, so the Drive backend and its callers are built to it.
- SC-R2 (low): plain() walks shared references again each time, so a value built with many shared sub-objects (two refs per level, 32 levels) takes about 2^32 steps before the size check: a hang, not a crash. Only the site's own code passes values, so low; a running byte budget or a Set of visited objects would bound it. Symbol-keyed properties are dropped silently by JSON.stringify (not refused); fine to note in the contract.
- SC-R3 (low): BackendError turns an unknown code into 'unavailable', which would hide a typo in a later backend from tests/backend-contract.mjs's "every error code is one of the contract's" test. Keep the given code on the error (for example err.cause or err.given) or throw a TypeError for an unknown code.
- Tests (low): the contract suite does not yet check (a) a writeDoc with a stale version after removeDoc is refused, (b) a failed first append leaves find() null, (c) remove() leaves rows untouched when one id is missing even after the table was reopened. The memory backend passes all three by reading; the Drive backend should be held to them.
- Nits: checkRows and docText read each cell or value more than once (a getter could change between check and copy; only own code calls them). The commit message carries a co-author line naming the model, against house rules.

## Result
Pass, final for code review for this branch (the memory backend and the contract as code). SC-R1 to settle in the contract text before or with the Drive backend branch; SC-R2, SC-R3 and the test gaps low. Merge also needs cl-8.security.
