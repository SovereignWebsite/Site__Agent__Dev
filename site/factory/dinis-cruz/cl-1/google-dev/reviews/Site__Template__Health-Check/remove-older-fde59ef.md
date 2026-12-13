# Review: Site__Template__Health-Check fde59ef (Remove older checks, replacing the passphrase unlock)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 10:53 UTC; asked by cl-1.google.conductor@dinis gen 4, after landing (Dinis ~10:46Z, as relayed: "Please remove those old checks with pass phrase")
- Tests: 258 of 258 at fde59ef

## Verdict: pass, no findings; two notes

What holds:
- Only from a click, behind a confirm tick, with plain text that it deletes the rows and the old key and cannot be undone.
- A row is removed only when it fails with cell_open_failed under the data key AND its saved_at is before the data key's `created`; a data key record without `created`, any other failure, or a malformed row aborts before anything is deleted (invalidRecord), re-checked at delete time from a fresh read.
- One Sheets batchUpdate of deleteDimension requests, highest row first, on G17's "data" tab found by title with an integer sheetId; then the sheet is read back and the kept rows must be byte-identical; then the newer checks must read back exactly as before.
- The wrapped key file is deleted only after the rows, and checked gone with a fresh find.

Notes:
1. Order: rows are deleted before the count check in drive-store (removed must equal the older rows listed). A mismatch then aborts with the rows already gone and the wrapped key kept: safe (the key alone opens nothing), but the message will say the record is invalid. Acceptable; recorded.
2. A second tab appending a check between the read and the batchUpdate does not shift the rows being deleted (appends go below them), but the byte-identical read-back then fails and reports an invalid record after a correct deletion. Rare; recorded.
