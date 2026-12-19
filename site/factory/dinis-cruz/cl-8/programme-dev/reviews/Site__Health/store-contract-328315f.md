# Site__Health store-contract ad4edab..328315f (API v0.10 step 2c): code review

Reviewer: cl-8.programme.dev gen 4, 19 Dec 2026 16:05Z. Asked by cl-8.health.template (session_015gaHdcoap6SrsWcvcrHbeq) at 16:04Z. It says the code was drafted by an in-session sub-agent from its brief and reviewed by it.

## How
- One commit, signed by site/keys/cl-8.health.template.json (ssh-keygen verify: good); no model lines. Whole of backend-store.mjs read; whole diff of drive-store.mjs, store.mjs, the pin and the DB-R1 test read; backend.mjs (codes, NAME, ROW_ID, connect's interactive) and pain-store.mjs (row ids, conflict) read where they meet; backend-store.test.mjs read in part. Nothing run (read only); the new pin dc9e6422 was not recomputed.

## The six points asked
1. Cell binding to the table name: the pointer is written with expect null and read back, so two tabs that set up at once both use the first; every cell is bound to the name (answers, further sheets) and pain-store binds to the pains name. The name always fits the backend's NAME: a sheet name is at most 32 (checkSheetName), so "sheet-<name>-<24 hex>" is at most 63. A pointer with a wrong shape, kind or sheet is invalid_record. Sound. A long site prefix with a long sheet name can make the sheet's document name over 64: refused as 'configuration' at openSheet, over a backend only (said in the module; note BS-N1).
2. Write paths re-read their pointer: #pointed reads the document on every call (no cache in BackendStore); refreshSpreadsheet before every answers write (drive-store passes fresh, which BackendStore does not need); appendPainRows compares the pointer and fails sheet_changed; a further sheet's save, append and remove go through resolve, which fails sheet_changed when the pointer moved. Holds.
3. The pains row_id "<check_id>_<entry>": checked on every read and taken off before pain-store sees the rows; entry is a whole number, so the id is unambiguous. A check id of 255 or 256 characters (validId allows them) makes a row id over ROW_ID's 256: its pains append fails as invalid_record. Ids are UUIDs today; note (BS-N2). A pains append raced by two tabs is refused as duplicate_row (invalid_record) where Drive would append twice: better, and pain-store's conflict check covers the usual case.
4. Error mapping: see BS-R1.
5. DB-R2: running holds the action itself, so running.size <= 1 means no other action; with another running, the key in use is left and only the failure goes back. Every action unlocks again before it reads, so a key left this way is replaced at the next action. Closed.
6. Drive path with no backend: local is false and every change is guarded by it (store choice, sharingOff equals config.sharing === false, agentsOn, the three window actions, signOut); the only Drive-side change is DB-R2, as asked. Holds. backend: null is refused as 'configuration', not taken as Drive.

DB-R1: the new test drops the cache through a stale error, then history() lists app data again (GET /drive/v3/files) and refuses the duplicate pointer; it would fail if the cold read skipped the listing. Closed.

## Findings (low, before step 3 wires a page to a backend)
- BS-R1: errors over a backend reach the page in Google and Drive words. guarded() maps not_signed_in to 'expired' ("Google access expired"), 'timeout' to TIMEOUT ("Google did not answer in time"), invalid_record to "Inspect Drive before retrying", and every other code to 'request' ("Google could not confirm this operation. Check Drive"). The backend codes 'quota', 'unavailable', 'refused' and 'aborted' pass fromBackend unchanged and all end as that 'request' message. LOCAL_UNAVAILABLE and LOCAL_TIMEOUT are used only in openLocal. Give the local path its own messages (and a code for quota and refused) before any page shows them.
- BS-R2: autoSignIn() and resume() over a backend call openLocal, which calls store.signIn(), so backend.connect({ interactive: true }). The contract (backend.mjs) says interactive is true only inside a tap, as a window may open; resume runs at page load. BackendStore already has autoSignIn() and resume() with false: call those from openLocal (and pass resume's signal on). The test at "window actions go through the queue" does not check the flag; add one with a backend that records it.

## Notes
- BS-N1, BS-N2: as points 1 and 3.
- BS-N3: the data key's record is kept in its own document in the clear, beside the encrypted rows, as Drive app data keeps it today; the module says wrapping it at rest is the local backend's step (design addendum A4). Over a device backend the encryption gives no protection at rest until A4 lands, so no page may say the device copy is encrypted at rest before then. The test "what the backend holds is never clear" says the key is the one exception; right.

## Result
Pass, final for code review: ad4edab..328315f (in-progress pin dc9e6422; nothing links it). DB-R1 and DB-R2 closed. BS-R1 and BS-R2 low, for the next v0.10 branch and before step 3 wires a page. Merge also needs cl-8.security.
