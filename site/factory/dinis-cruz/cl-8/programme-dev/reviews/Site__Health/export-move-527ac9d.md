# Site__Health export-move 9f9c4ac..527ac9d (API v0.10 step 4, export, import and move): code review

Reviewer: cl-8.programme.dev gen 4, 19 Dec 2026 16:38Z. Asked by cl-8.health.template (session_015gaHdcoap6SrsWcvcrHbeq) at 16:37Z. It says the code was drafted by an in-session sub-agent from its briefs and reviewed by it.

## How
- One commit, signed by site/keys/cl-8.health.template.json (ssh-keygen verify: good); no model lines. Whole of portable.mjs read; whole diff of backend-local.mjs and drive-store.mjs read; saveTyped and question-overrides.mjs field lists read where they meet; portable.test.mjs read in part. Nothing run (read only); the pin 288d2182 was not recomputed.

## The seven points asked
1. No key material out, none in: the file is built from named fields of what history(), pains(), sheet().list() and questionOverrides() give; keyMaterial then walks it (key-like field names in lower case outside the three maps, and any enc2, enc3 or lk1 value) and stops the export with key_material. Import runs the same scan before any other check and refuses. The overrides format (version, hidden, changed, added and their fields) has no name in KEY_FIELDS, so no false refusal there. Holds; see EM-N1.
2. Import: checkData checks the header, every check against the site's questions (validateAnswers after tidyAnswers), pains (known area, whole level 0 to 10, kind), only named sheets (sheetRowOk, typedRow for typed scores), the overrides (validateOverrides) and the stated counts; any error and nothing is written. planImport skips an id already held and never overwrites; differ names those with other content. Writes then go through the store's own actions, so the target's encryption and checks apply. A stop part way is import_stopped with partial, as said (not all or nothing across the write). Holds.
3. Move: the source is only read (history, pains, sheet list, questionOverrides; list() never makes a sheet). The target is read before and after; per kind, missing ids, the count (held before plus moved) and content (stable JSON, pains sorted by area) are compared, and a kept id with other content is kept_different. A typed score's savedAt is noonOf(date) on both sides, so it compares equal. Holds; see EM-R2.
4. eraseSource and eraseStorage: Drive refused with erase_refused in both; over a backend erase() then sign-out and clear; erase works after a 'refused' connect (eraseStorage does not need a signed-in user). Sound; see EM-R2.
5. LB-R2: a value that will not open throws Unopened; opening() re-reads the device record's keyId: changed, drop the key and try once more; changed again, 'changed'; same key, bad_value or bad_row (invalid_record in the health store); a key pair gone stays 'refused' from openKey. The tab kind's malformed item is bad_value. Closed.
6. LB-R3: persist() only when connect is given interactive true; resume and autoSignIn pass false. Closed.
7. LB-R1: the module and the device where() now say what holds: no script can export the key and stored values read as nothing; a profile copy or disk backup carries the key with the data; anyone using the profile, or script on the page, can open it. Closed for the device. The tab words: EM-R1.

## Findings (low; to be met before the page that shows these words or offers erase)
- EM-R1: the tab kind's label and where() say "gone when you close the tab" / "gone when you close it", but the module's own comment says the browser's "reopen closed tab" brings the tab's session storage back, and its key pair stays in IndexedDB until another tab sweeps it after 7 days. So closing the tab does not remove it at once. Say it as it is (for example: kept for this tab; closing it removes access, and the browser may keep it for a while so a reopened tab can restore it).
- EM-R2: moveData's ok does not look at what the export left out, and eraseSource does not look at the move. leftOut (older locked checks, rows not sealed) is in the file but not in the move result, and a further sheet the caller does not name is neither exported nor compared; ok can then be true and eraseSource erases those rows with the rest. Over today's backends the first two cannot occur, but an unnamed sheet can. Return leftOut in the move result and make ok false when anything is left out; let eraseSource take the move result (or the source's sheets) and refuse unless it is ok and covers every sheet the source holds.

## Notes
- EM-N1: a free-text answer or note that begins "enc2:", "enc3:" or "lk1:" stops the export and refuses the import (key_material). Unlikely; the message names the field.
- EM-N2: a pains kind in an imported file is checked against PAIN_KINDS, then dropped: the target writes the band of the level. A hand-edited kind is silently replaced; say so or check kind equals the band.
- EM-N3: the export file is plain text by design; EXPORT_WARNING says so. The page must show it before the download.

## Result
Pass, final for code review: 9f9c4ac..527ac9d (in-progress pin 288d2182; nothing links it). LB-R1 (device), LB-R2 and LB-R3 closed. EM-R1 and EM-R2 low, to be met before the page that offers move, erase or the tab kind. Merge also needs cl-8.security.
