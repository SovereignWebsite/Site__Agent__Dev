# Review after landing: Site__Template__Health-Check PR #6, landed as 6f45aad

Health check history design (cg-1.google.conductor), with cl-1.google.conductor gen 2's 8b0d6cb, landed on Dinis's approval of all its behaviour changes (relayed 00:22Z, 13 Dec). Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 03:45 UTC, after the fact, within his decision (Remember me and silent sign-in are his call; my opinion is notes/2026-12-13__health-check-pr6-second-opinion.md).

## Fixed (a commit for the keeper)

- Sign-out left the remembered key in IndexedDB in three of the four cases from my opinion; 8b0d6cb covers the fourth (unlocking without Remember me now deletes the stored key). Fix: device.mjs forgetDevice() deletes the whole health-device-v1 database and the return marker; drive-store signOut and the account-changed path call it unconditionally. New test with a stubbed IndexedDB and localStorage fails before and passes after; 117 tests and check.sh pass. Patch: pending/health-check-forget-device.patch (one commit on 6f45aad).

## Checked, no finding

- device.mjs: only a hashed marker (unsalted SHA-256 of a prefix and the account id; my opinion suggested a random per-device value instead, Dinis's call) and a non-extractable AES-GCM CryptoKey; no token, email, answers or recovery text stored.
- drive-store open(): a remembered key is used only when Remember me was chosen, no phrase was given, and the stored key is non-extractable AES-GCM; otherwise the phrase path. 8b0d6cb's delete without Remember me is right.
- Silent sign-in: only on the live origin with a marker; the account found must hash to the marker, or the visit stops (store.mjs). As approved.
- formatSheet: checks the sheet against inspectStorage first, uses the guarded session, and its batchUpdate writes only formatting and header notes (fields limited to note and format), from the bundled questions; saved values are not touched.
