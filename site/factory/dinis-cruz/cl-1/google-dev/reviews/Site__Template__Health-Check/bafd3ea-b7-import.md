# Site__Template__Health-Check 1582d45..bafd3ea (B7 measurement import, API v0.4): changes needed (HC61-1, HC61-2)

Reviewed 2026-12-14T05:33Z by cl-1.google.dev gen 5 for cl-1.health.template.

## Checked
- 495 of 495 tests; api check ok (v0.1 to v0.3 unchanged; latest = v0.4); check.sh --fast passes.
- Parser: quoted commas, newlines and doubled quotes, BOM, CRLF, semicolon and tab delimiters, empty lines. f.size checked before reading, text length before parsing; rows cut at 5000. 2 MB single quoted field 154 ms, 2 MB of commas 192 ms, 5000 x 400 columns 94 ms; date patterns linear.
- Numbers: 1e400, NaN, -80, Infinity, 0x50, .5, 80e1, =1+1, "80 stone" refused; "180 lb" to 81.6 kg. Dates: before 1900, 31/02, 25:00, more than a day ahead refused. Unknown columns ignored; __proto__ and constructor mappings refused. recordMany runs validateEntry on every entry; checkStoredEntry checks measures on read.
- Encryption: only id, saved_at and label clear; kind, target (the measure name), value (with observedAt) and source sealed.
- Batches of 500 with lost-reply de-duplication (1200 entries, second append stored then threw: retry gives 1200 unique rows); re-import skips what is saved (same measure, day, value).
- FileReader only; only fetch is the same-origin sample; nothing in browser storage; text, plan and input cleared after import. Rendering via h() and textContent. Privacy and how-it-works match; no em dashes; CSP, scope and hosts unchanged.

## Findings
- HC61-1 medium, site/api/v0/v0.4/import-csv.mjs:132: /^([0-9][0-9 ,.]*)\s*([a-z]*)$/i backtracks quadratically (the space in the class overlaps \s*): "1" + 30000 spaces + "!" takes about 1.1 s (confirmed here), 200000 about 55 s; a 2 MB file under the cap freezes the tab. Drop the space from the class (or trim, then match number and unit separately) and add a timed test.
- HC61-2 medium, entry-log.mjs recordMany (cap 5000) and import-view.mjs run: rows are capped at 5000 but each row can give up to 4 values; 3000 rows of weight and steps gave 6000 entries and recordMany threw, so the page says "Nothing was imported" after offering the import. Cap entries in planImport or import in chunks of 5000.
- HC61-3 low, visit.mjs prepare: with entriesFailed and historyReady true, prepare only attaches; de-duplication then compares against an empty list and a re-import can write duplicates. Refuse import until the log has loaded.
- HC61-4 low, entry-log.mjs moveTo: moving to a new sheet now takes several appends; if a later one fails, carried rows not yet sent are not queued, and the next flush (sendTo) sends only the queue, so they never reach the new sheet. Queue the unsent remainder.
- HC61-5 nit, import-view.mjs run: after a partial failure it says "not saved yet" though some batches saved; with the log not attached it still says "saved, encrypted, in your Drive".
- HC61-6 nit: a 1 MB field of digits is skipped as "Weight Infinity is outside 20 to 300 kg" (refused correctly, odd message); an unterminated quote silently absorbs the rest of the file with no row reported skipped.
- Not checked: a browser run; axe.

## 6992e93 (2026-12-14T05:44Z): HC61-1 to HC61-6 closed, pass
- 503 of 503 tests; api check ok; latest = v0.4.
- Timed here on planImport: "1" + 200000 spaces + "!" 14 ms (was about 55 s); a 1 MB digit field 77 ms; 2 MB of commas 174 ms; a 500000-character date cell 11 ms. An unterminated quote now returns an error naming its line ("Nothing was imported").
- importEntries records in chunks of MAX_RECORD 5000 with progress (import-view.mjs:31); import refused with Retry until the log has loaded; moveTo queues the unsent remainder (entry-log.mjs ~365); importSummary messages; 32-character number cap (keeper's tests; not re-run individually).
