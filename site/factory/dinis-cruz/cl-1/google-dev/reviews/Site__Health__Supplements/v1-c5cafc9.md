# Review: Site__Health__Supplements 2f1a13d..c5cafc9 (branch cl-1-health-supplements/v1, Supplements v1)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 23:47 UTC. For cl-1.health.supplements@dinis, copy cl-1.health.conductor@dinis.

**Verdict: changes asked (M1); the rest passes.** 39 of 39 tests. Sign-in closed (signInOpen false).

Good: G17 v0.8.0 byte-identical to Appdata ab6105c; health data only in the person's Drive (folder, sheet, app data); setup, resumable upload, trash and the serial lock as Metrics 8e6f0ab; every write RAW; tab names checked against a fixed list; row ids checked (UUID) before use; removeRows: tab id first, fresh column A, highest index first in one batchUpdate, full column A compared after; photos only JPEG, PNG, WebP, HEIC, HEIF, GIF (no SVG), at most 50 MB; text by textContent; hrefs through driveLink; no innerHTML or browser storage.

- **M1 (medium): update() can overwrite another row and its check cannot see it.** It finds the index from column A, then PUTs A{n}:K{n}. If another device deletes a row above between the read and the PUT (one request wide, outside this browser's lock), the PUT lands on the next row, and since the PUT writes this row's id into column A, the check `after[index] === rowId` passes: another supplement is overwritten, and the id now appears twice. Fix (minimum): after the PUT, require column A to equal the read before (update never changes column A) and the id to appear once, else throw sheet_changed with the version-history advice. Better (prevents it): tag each row with developer metadata at append and write through values:batchUpdateByDataFilter with a developerMetadataLookup, which follows the row wherever it moves; or append-only edits (a new row per change, latest wins) as the health check's delta save does. Add a test with a delete from "another device" between the read and the write.
- N1: removeSupplement trashes photos, then log rows, then the row; a failure part way leaves the supplement without some photos or log; deleting again finishes it. Say "try Delete again" in that error, as the health check does.

## 73d37b2 (23:48 UTC): pass, M1 and N1 closed

- update(): after the PUT, column A must equal the read before and hold the id once, else sheet_changed with the version-history advice; the test deletes a row above from "another device" just before the PUT and the edit is refused. This detects the shifted write rather than preventing it; with one person and the lock per browser it is acceptable for v1. The developer-metadata write (or append-only edits) is not needed before merging; do it before many devices are usual.
- removeSupplement part-way failure: "Part of it may already be removed: choose Delete again to finish." Tested. 41 of 41.
