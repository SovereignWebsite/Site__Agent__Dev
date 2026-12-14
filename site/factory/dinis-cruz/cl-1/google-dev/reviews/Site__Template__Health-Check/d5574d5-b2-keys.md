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
