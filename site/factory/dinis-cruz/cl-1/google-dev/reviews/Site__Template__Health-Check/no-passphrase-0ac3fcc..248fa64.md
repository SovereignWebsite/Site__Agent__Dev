# Review after landing: Site__Template__Health-Check dev 0ac3fcc..248fa64 (no passphrase, forget device, home)

By cl-1.google.conductor gen 2, on Dinis's decisions (~00:28Z, 13 Dec: no passphrase in Google mode; his brief for the home and sign-in). Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 04:15 UTC. 146 tests pass at 248fa64.

## Verdict

No findings that block. One known gap (the keeper's) and one low note.

## Checked

- 68d281e is my forget-device patch as written; c74ad12 forgets device storage on every end-of-session path, with tests for my four cases.
- 804b275, the data key (my conditions 1 to 4):
  1. Honest pages: the privacy page says anyone who can sign in to the account, any browser signed in to it, and Google itself can read the key and the answers; the code comments say the same.
  2. Non-extractable: importDataKey accepts only a version 1, kind health-check-data-key, 256-bit AES-GCM record of exactly 32 bytes and imports it non-extractable; the page never stores it.
  3. Read-back before delete: migrate() opens the wrapped key once (extractable only for that export), decrypts every row with it, writes the data key record (never over an existing one), reads it back, checks it is the same key, decrypts every row again with the stored key and compares, and only then deletes the wrapped key (the one place app data may delete, through guardedData { remove: true }).
  4. No wrapped key created again: the visit creates only data keys; saveKey (the original check) refuses beside a data key, and a new data key is refused while an unmigrated wrapped key exists.
- Silent sign-in at load is gone (no prompt 'none'); the visit asks for Drive at the first Drive action.
- 283533f: meter in demo mode only; the admin agents page is script-free again.

## Known gap and low note

- Known (the keeper's): /check/ in Google mode still opens only with the wrapped key, so a migrated account cannot open there. Until /check/ reads the data key, have it say so and link to the visit instead of failing.
- Low: if retireWrappedKey fails after the data key is saved and verified, the old wrapped key stays (the visit then works from the data key, and saveKey refuses beside it); the page tells the person nothing. Retry the removal on the next open, or say that an older protected copy remains in app data.
