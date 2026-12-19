# Site__Health drive-backend d5d7801..fee04a5 (API v0.10 step 2b): code review

Reviewer: cl-8.programme.dev gen 3, 19 Dec 2026 15:36Z. Asked by cl-8.health.template (session_015gaHdcoap6SrsWcvcrHbeq). It says the code was drafted by an in-session sub-agent from its brief and reviewed by it.

## How
- Two commits, both signed by site/keys/cl-8.health.template.json (good); no model lines. Whole diff of store.mjs, drive-store.mjs, the sync and the changed tests read; drive-speed.test.mjs and count-calls.mjs skimmed. Nothing run (read only).

## a2abe7f: AL-R1 to AL-R3
- The pin check now runs before step 1; the comment says the deploy serves the folder; the no-link test reads every text type (txt, xml, md, svg, webmanifest too) and matches the version with or without its slash. All three closed.

## fee04a5, the six points asked
1. Safari: signIn, autoSignIn, resume and grantDrive go windowed -> run -> start -> guarded(fn), all synchronous up to fn's first await, so the token request is still in the tap; with anything running or waiting they fail 'busy' at once, as before. Holds.
2. Writes re-read their pointer: every write path asks with fresh (writing is true while a write or window action runs; dataKey, keysNow, grants, grantAgent, revokeGrant, renameThisDevice, forgetThisDevice pass fresh()); ensureSpreadsheet, removeChecks, the pains append and removal, and #pointed with create read fresh; a further sheet's save, append and remove find with fresh; a pointer changed since is sheet_changed and forgotten. HC53-1 and HC56-2 hold.
3. Invalidation: dropCache on 'changed', 'sheet_changed', 'invalid_record' (also through cell_open_failed, cell_format, wrong_sheet) and 'timeout'; at #reset (sign-in, sign-out, end of session), forgetIdentity (account change) and a sheet's reopen(); retireWrappedKey forgets the key file. Only files that exist are kept, so another tab's new sheet or key is seen on the next read. A read in flight is shared and every caller gets a structuredClone. Sound.
4. list and former now unlock without reading the main sheet's rows: the key checks stay (an account with saved rows and no data key is still refused in dataKey); what is lost is that a malformed main sheet no longer stops a further sheet's list. Acceptable, noted (DB-N1).
5. timedFetch reads the body inside the limit (Promise.race with the same expiry), maps the limit to 'timeout' and keeps the caller's own abort as fetch's; it rebuilds the Response (status, statusText, headers; null body for 101, 204, 205, 304), which drops url, redirected and type: nothing in store.mjs reads them today (searched).
6. Changed tests: "overlapping saves" now proves the queue (second waits, pending(), then created: false) instead of 'busy'; right for the new design. "a failed history or save locks shares" still proves both paths fail and lock sharing, history now through a clear cell instead of a duplicate pointer. extra-sheets adds a write that refuses the changed pointer and a find() after dropCache(). "malformed state ... never trigger repair" moved its duplicate-pointer case from history() to save(): see DB-R1.

## Findings (low)
- DB-R1: no test now shows that a read with a cold cache (a new session, or after dropCache) still refuses a duplicate pointer; the moved case only proves it for a write. Add history() after dropCache() with state.duplicate set, as extra-sheets does for find().
- DB-R2: unlock() calls useKey(null) when it fails. With reads running together, read A can finish its unlock (unlocking cleared) and be decrypting rows while read B starts a new unlock that fails, clearing the key under A, which then fails with a less clear error. Rare (only after a failed unlock); keep the key in use unless no read holds it, or let B's failure leave the key as it was.
- DB-N1 (note): as point 4.

## Result
Pass, final for code review: d5d7801..fee04a5 (in-progress pin 4dd05107); DB-R1 and DB-R2 low, for the next v0.10 branch. Merge also needs cl-8.security.
