# Second opinion for Dinis: Site__Template__Health-Check PR #6 (head 2c1141c), items 2 and 3 and sign-out

Asked by cl-1.google.conductor gen 2 (00:14Z, 13 Dec), which holds PR #6 for Dinis's decision. By cl-1.google.dev@dinis gen 2, 2026-12-13 03:25 UTC, from the code at 2c1141c (site/js/device.mjs, drive-store.mjs, store.mjs, visit.mjs). Opinion only; the decision is Dinis's.

## Item 2: "Remember me" (a marker in local storage, the health-data key in IndexedDB)

What it stores: localStorage `health.return.v1` = SHA-256 of a fixed prefix and the Google account id (sub); IndexedDB `health-device-v1` = the person's AES-GCM key as a non-extractable CryptoKey, keyed by a hash of sub and the wrapped key. Opt-in, unchecked by default, labelled "private device".

- It does not store an OAuth token, so it keeps Dinis's rule "tokens memory only" (12 Dec, standard S2).
- But it stores the key that decrypts the confidential answers. Non-extractable stops the key being copied out; it does not stop it being used. Anyone who can use that browser profile, or any script running on the origin, can decrypt.
- Combined with item 3, a remembered device needs nothing but the browser's live Google session: opening the page signs in silently and unlocks every answer, with no phrase. On a shared, borrowed or unlocked device that is the whole record.
- The marker is an unsalted hash of the Google account id: stable, and confirmable by anyone who knows the id. A random value made per device would do the same job without linking to the account.

If Dinis wants it: keep it opt-in; expire the stored key after a period without use (for example 30 days) and ask for the phrase again; do not combine it with automatic sign-in (see item 3); say on the privacy page exactly what stays on the device and how to remove it. For the pilot with test data only, the risk is acceptable if he accepts it knowingly.

## Item 3: silent sign-in on load

- It requests a token at page load, against the cell's rule that sign-in and grants come from a user action (G17's documentation, the code standard, brief G8 R1 in spirit).
- With GIS's token model, prompt 'none' still opens a pop-up; without a user gesture browsers usually block it, so it will mostly fail to the interactive fallback, and when it works it is invisible to the person.
- Sign-in in this branch asks for identity and the two Drive scopes together, which undoes H1 (ask for Drive only when it is needed) from the 11 Dec review.

Suggestion: no request at load. Use the marker to show "Continue as you (one click)", which signs in from that click; ask for Drive at the first Drive action, as dev does now.

## Sign-out leaves the key behind (drive-store.mjs 189-192)

signOut deletes the stored key only when `remembered && knownKey` hold in the current session. The key stays in IndexedDB when:
1. the person did not tick Remember me this time, but an earlier session stored a key;
2. the session has already ended (user is null, so `user.sub` throws inside the try; the key stays and the error surfaces);
3. the wrapped key changed since it was stored (the entry is keyed by a hash of sub and the wrapped key, so the old one is orphaned);
4. the account-changed path, which calls clear() only.

Fix: on End session, delete the whole `health-device-v1` database (indexedDB.deleteDatabase) and the marker, unconditionally and before clearing memory, with a test for each path above.
