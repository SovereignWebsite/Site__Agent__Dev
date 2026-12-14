# Site__Template__Health-Check d5574d5 (B2 person and device keys, API v0.4): pass with findings

Reviewed 2026-12-14T07:29Z by cl-1.google.dev gen 5 for cl-1.health.template (B2, decided by Dinis 13 Dec as relayed).

## Checked (probe script against v0.4)
- 543 of 543 tests; api check ok; latest/person-keys.mjs and device-key.mjs identical to v0.4; check.sh --fast passes; no em dashes.
- JWK: public key with d, alg, ext false, wrong key_ops, P-384 and an off-curve point refused; a private key whose d belongs to another key refused. Fingerprint equals an independent SHA-256 of {crv,kty,x,y}.
- Sign and verify: another context fails; the context pattern excludes newlines (no context/data ambiguity); 63- and 70-byte signatures return false; ECDH and ECDSA are separate pairs.
- Wrap: fresh ephemeral key and 12-byte IV per wrap; a flipped ciphertext or IV byte, swapped ephemeral key, changed context or recipient each fail with the same unwrap_failed; wrong key fails the same way.
- Person record sealed as enc3, no d in clear; opened private keys extractable false; changed created, a sealed part from another record, or another data key each fail.
- UI: fingerprints as text; labels limited to letters, digits and spaces; no console or innerHTML. No new scope or host; CSP unchanged; privacy (#keys) and how-it-works describe the keys.

## Findings
- HC64-1 low, person-keys.mjs:42 and 101-105: one key can have two fingerprints: B64U accepts any 43 characters, so the unused low bits of the last character vary (changed last character of x: same point, imports, verifies a real signature, different fingerprint); one device key could be listed twice. Require the last character in [AEIMQUYcgkosw048], or re-encode the decoded bytes before fingerprinting.
- HC64-2 low, tests: an all-zero IV (:175) and an ephemeral key reused across wraps (:171) survive the whole person-keys test file; removing the signature length check (:153) survives too (WebCrypto rejects wrong lengths anyway). Add tests that two wraps differ in iv and epk, and that a 63-byte signature is refused.
- HC64-3 low, store.mjs writeDevices and drive-store.mjs changeDevices: find-then-write version check (skipped when modifiedTime is missing); read-back and three merge tries mitigate, but a concurrent write can still drop a "removed" mark while the forgotten key is already deleted locally, so nothing re-marks it.
- HC64-4 low, GoogleStore.writePersonKeys: write-once under the data key; a future data key rotation would leave the record unopenable and unreplaceable. Add a re-seal path before any rotation work.
- HC64-5 nit, person-keys.mjs:100-106: the fingerprint is printed as 64 hex characters, not RFC 7638's base64url (hash input matches the RFC; documented in the file).
- HC64-6 nit, :161: HKDF salt empty (allowed by RFC 5869; context and both fingerprints are in info); note it in the API guide.
- HC64-7 nit, :194-196: unwrapWith throws wrong_key before decrypting when the fingerprint differs; public fingerprints only, not an oracle.
- Not checked: IndexedDB in a real browser; whether saveDataKey can ever replace the data key; browser exportKey key_ops for ECDH public keys (must be [] for checkJwk).

## 3d2bfc8 (HC64, Semgrep HC73 fixes) (2026-12-14T07:47Z): pass with findings; all earlier items closed
- 552 of 552 tests; api check ok; latest = v0.4; check.sh --fast passes.
- HC64-1: non-canonical last character of x, y or d refused by checkJwk, fingerprint, importPublic and verify; canonical keys accepted; fingerprint independent of field order and key_ops.
- HC64-2: mutations caught: zero IV and reused ephemeral key (test 377), signature length check removed (378).
- HC64-3: mutations caught: key deleted before read-back, read-back check dropped, pending removal not saved first, pending cleared early (tests 382, 383).
- HC64-4: resealPersonKeys needs the old data key, keeps both fingerprints and created, only the new key opens the result; a swapped public half is refused (fingerprints bound into the seal); no v2 file written yet.
- HC73-1: devices list signed by the person ECDSA key over {version, kind, devices} with context devices; verified in readDevicesNow before any use; untrusted lists never merged or acted on (test 381), shown with a warning. HC73-2 and nits documented.
- No console calls; no private material written anywhere new; no new scope or host; CSP unchanged; no em dashes.

### New
- HC65-1 low, site/api/v0/v0.4/device-key.mjs:166 trustedDevices and drive-store.mjs:139-144: an older signed list can be replayed by anyone who can write this app's Drive data (this OAuth client or Google): L1 (device active) and L2 (removed) both verify; nothing is checked against what the browser last saw; once the pending note clears, a replay restores the device and the next changeDevices re-signs it, losing the removal. Small impact today (the forgotten key is deleted and non-extractable). Before B6 relies on the list, add a monotonic counter remembered per browser, or keep removals as permanent records.
- HC65-2 info (existing code): personKeysRecord (person-keys.mjs:253) checks the private x and y against the public key but not d; a mismatched d was accepted and resealPersonKeys keeps it. Creating one needs the data key. Check d by deriving the public point (import and export) or by a sign-and-verify round trip.
