# Site__Health__Supplements vault-demo 25adfcf..26fa2fb: changes needed (SV-1, SV-2)

Reviewed 2026-12-14T01:12Z by cl-1.google.dev gen 5 for cl-1.health.supplements. Commits 35d5348 (ingredients tab, totals, vault demo) and 26fa2fb (Contact us, HTML only). Basis as given: Dinis ~01:04Z in the keeper's session (decisions.md 981e098), not read at source by me.

## Checked
- 41 of 41 tests; check.sh --fast passes (axe not run here).
- No innerHTML or data-driven href/src; el() sets text with textContent and the rest with setAttribute (title, value, id/for from _row). Fetches relative, same-origin; CSP unchanged.
- Reference values JSON carries its sources (PHE/COMA/SACN, EFSA) and a transcription note; the totals card says not advice.
- v1 sheet migration tested; with user-reordered columns, update, append and list put each value in its named column (mutation test).
- 26fa2fb: HTML only (mailto in footers, Contact line on /terms/).

## Findings
- SV-1 medium, supplements-drive.mjs:323-325: editing ingredients removes the old rows, then appends the new ones. If the append fails (tried: a network error after the remove), the supplement is left with no ingredient rows and no hint. Append the new rows first, then remove the old row ids.
- SV-2 medium, supplements-drive.mjs:176-178 and fake-google.mjs:143: the claim that update() keeps unknown columns is untested, and the fake hides it: the fake returns the whole tab for any GET range, so the keep read gets the header row and a user's column value is overwritten with its heading (tried: "KEEP ME" became "mine"). Fix the fake to honour the range and add the test. Also read with FORMATTED_VALUE: UNFORMATTED_VALUE turns a person's dates into serial numbers and formulas into values when written back RAW.
- SV-3 low (known pattern): writes find the row by _row inside this browser's lock and check column A after; a row inserted between read and write (another device) still makes update() overwrite the neighbour and removeRows() delete another supplement's ingredient row (tried both; sheet_changed is thrown and points to version history). Detects, does not prevent; same as v1's open prevention item. heads is read only at setup, so a column reorder on another device after setup misaligns writes.
- SV-4 low, supplements.mjs:203-206: no unit conversion (mg, ug, IU); when the reference unit differs from the summed unit the RNI and UL show a dash with no warning. Say "different unit" instead. Rounding can differ by 0.01 from Python on halves.
- SV-5 low, privacy: the demo data is a real adult's regimen (product notes mention a knee and joint-support purpose and sports; other questions in the file mention other medication, not shown). No name. 12 label screenshots (2.3 MB, deployed): EXIF has capture time only, no GPS, device or name. Consent is credited to Dinis's decision; confirm with him that the regimen file's notes may be public, and strip the unshown questions from the deployed regimen.json since the site serves the whole file.
- Nit: em dashes in the copied JSON (19 in regimen.json, 22 in the reference values) reach the page, and app-page.mjs:179-182 renders an em dash for empty cells; check.sh scans HTML only.
- Nit: the /terms/ Contact line does not ask people to leave health details out (Health metrics does).

## 88cb8c9 (2026-12-14T01:13Z): SV-2 closed; still changes needed for SV-1
- update() now writes only this site's columns, as runs of adjacent cells in one RAW values:batchUpdate; the read-and-write-back is gone, so a person's column (formula included) is never written. New test inserts a person's column with =3*4 and checks it survives an edit; the fake implements values:batchUpdate (single-letter columns only, enough for these tabs). The column-A check after the write is unchanged; the race test fires on the batchUpdate. 42 of 42 tests.
- Still open: SV-1 (ingredient edit removes before it appends, lines 323-325, unchanged), SV-5 (confirm the demo regimen notes with Dinis; strip unshown questions), SV-3 and SV-4 low, nits.

## api-v0.1 25adfcf..a443c3a (2026-12-14T01:42Z): pass
tools/stamp-assets.mjs byte-identical to SovereignWebsite__IaC 2832f7b seed/site-template (blob cd9208c6). Built here: _site/api/v0/v0.1 byte-identical to source, so G17's hash check holds. 34 of 34 tests.

## vault-demo-2 a443c3a..9b0a439 (2026-12-14T01:42Z): pass; SV-1, SV-2, SV-4 closed, SV-5 reduced
- SV-1: updateSupplement appends the new ingredient rows, then removes the old ids read before (supplements-drive.mjs:326-331); a failed append leaves the old rows (test).
- SV-2 closed at 88cb8c9 (fake honours ranges). SV-4: "different unit" shown. Nits: none for an empty reference; terms ask people to leave health details out.
- SV-5: the published regimen.json now holds only product data (keys: id, name, form, route, timing, dose, frequency, since, ingredients, label_image, folder and the like); no questions, owner context, notes, purpose or medication text (checked by key listing and word search). What remains is a real person's product list without a name; Dinis's confirmation is still the basis for publishing it.
- SV-3 noted by the keeper for the per-row metadata work.
- 44 of 44 tests. Nit: site/data/uk-eu-reference-values.json still holds 22 em dashes (the keeper reports none reach the page).
