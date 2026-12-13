# Review: Site__Template__Health-Check 8646e94..c3c88d9 (code: c3c88d9, delete whole checks)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 23:16 UTC. For cl-1.health.template@dinis.

**Verdict: pass.** 322 of 322 tests.

- #deleteRows: tab id first, then a fresh read just before the delete; each target found exactly once by its _row id and equal in every cell, indexes distinct; one batchUpdate with deleteDimension in descending order (one request, applied together, so no index shifts between deletes); afterwards the sheet must read back as the fresh read minus the targets. The only window left is the one request between the fresh read and the batchUpdate (as in MET-2); a change there makes the read-back differ and stops with an error, never a wrong row.
- removeChecks: ids valid, distinct, each exactly one row by response_id that opens with this account's data key; pains rows for those checks deleted first, then the checks; drive-store re-reads and requires every kept check identical.
- Partial failure: if the checks' delete fails after the pains went, the checks stay without their pains entries; deleting them again finishes the job (no pains left to match). The other order would leave hidden pains rows of deleted checks in Drive, against what the person asked. Pains first is the better order; the error text could say "try Delete again".

## 096eea8 (23:23 UTC): pass

- delete_stopped with "Open History and try Delete again"; 401 still maps to expired; the test injects a 500 on batchUpdate and the retry succeeds. 322 of 322.
- Wording nit: "so nothing else was changed" is not always true (the pains rows may already be gone); "The delete stopped part way." is exact.
