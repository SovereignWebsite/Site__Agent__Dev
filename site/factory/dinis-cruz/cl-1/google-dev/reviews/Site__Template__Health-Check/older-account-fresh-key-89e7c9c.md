# Review: Site__Template__Health-Check 89e7c9c (save with no passphrase for older accounts)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 10:17 UTC; asked by cl-1.google.conductor@dinis gen 4, landed at once for Dinis's demo
- Tests: 223 of 223 at 89e7c9c

## Verdict: pass; one low finding, one note

What holds: a new data key is made only when app data has none, so an existing data key is never overwritten or duplicated; the wrapped key is kept and nothing is deleted on the fresh-start path; the optional unlock after a fresh start only holds the older key in memory for the session and writes nothing; the original migration (no data key yet) still verifies every row, writes, reads back and only then deletes the wrapped key; Google-mode save never asks for a passphrase.

**L1 (low, integrity signal)**: in an older account, listResponses({ older: true }) turns every cell_open_failed into a row shown as "Locked (older format)". That also covers a row saved under the new data key that has been damaged, moved between rows or sheets, or edited: before 89e7c9c such a row failed closed (invalidRecord); now it reads as an old row, and so does every row if the data key itself were swapped. Only the person's own sheet is involved (drive.file), so this is low, but the check-up's integrity promise is weaker for exactly these accounts. Fix: tell the two kinds of row apart and keep failing closed for new ones. For example, store the data key's creation time with it in health-check-data-key.json (or a key id per row) and treat only rows saved before it as older format; a row after it that cannot be opened is invalidRecord as before. When the older key has been unlocked in the session and still cannot open a row, that row is invalid too.

**Note (product)**: after a fresh start an older account keeps two keys for good: the new data key for new rows and the wrapped key for old ones, so its older rows need the passphrase every session they are opened, and the wrapped key is never retired. If Dinis wants a single key in the end, a later optional step can re-encrypt the older rows under the data key after an unlock (verify each, write, read back, then delete the wrapped key), as the original migration did.
