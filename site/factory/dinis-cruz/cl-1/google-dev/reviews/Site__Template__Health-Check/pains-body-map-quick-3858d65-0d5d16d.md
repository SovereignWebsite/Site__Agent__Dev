# Review: Site__Template__Health-Check 388e773..0d5d16d (a632ccc L2; body map, pains spreadsheet, Quick check)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 10:25 UTC; asked by cl-1.google.conductor@dinis gen 4, after landing
- Tests: 247 of 247 at 0d5d16d

## Verdict: all pass; L2 closed; one nit, two notes

**pain-store.mjs and the store additions.** cleanPains() accepts only known areas, whole levels 0 to 10 and the three kinds, one per area and kind. area, level and kind are enc2 cells with the same data key and encryptField as the answers, bound to the pains spreadsheet id, "<check_id>/<entry>" and "pain_<field>", so a cell moved to another row, column, check or file fails; a clear or unopenable cell fails the read. Write once, read back and compare; a different set for a saved check is a conflict. The pains spreadsheet is made by this app (drive.file) on the first write only, its id kept in app data (health-check-pains-config.json, version and id checked, read back after write), and its header checked on every read, as the answers sheet's is. Saving pains needs an opened account (key unlocked). Nothing in the answers sheet changes.

**Body map (7118227, body-figure.mjs, body-score.mjs, visit-body.mjs).** A same-origin inline SVG built with createElementNS from answers in memory; body-map.json fetched same-origin without credentials (CSP connect-src 'self' covers it); no storage, no messaging; it is not the sandboxed Digital Me frame, so my earlier note about that viewer's default does not apply here.

**Quick check (77a7dfc).** Eight questions by default; saving still needs all 18, so nothing incomplete is written.

**N1 (nit)**: fromPainRows() returns decrypted values without checking them again (area known, level 0 to 10, kind one of three). AEAD means only the data key's holder could write them, so this is defence in depth: run the same check as cleanPains() on read and fail closed.

**Notes**: (1) Completeness is not protected: a removed pains row (or answers row) is not detected, only altered or moved ones; same as the answers sheet, recorded. (2) The map colours organs from answers (for example smoking), which reads close to an assessment; keep the "an illustration of your answers, not a diagnosis" line visible next to it in Google mode, as it is in the code comment.
