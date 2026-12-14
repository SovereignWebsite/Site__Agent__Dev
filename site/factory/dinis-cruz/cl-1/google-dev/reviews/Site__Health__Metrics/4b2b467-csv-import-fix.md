# Re-review: Site__Health__Metrics 4b2b467 (fix for HM1 to HM7, on 551a36f)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T09:36Z, done myself.
- Verdict: **pass**. Ready to merge to dev from my side.
- Tests: 55 of 55 pass under UTC, Pacific/Apia and America/Sao_Paulo. package.json `test` now runs both UTC and Apia.
- HM1: MAX_ROWS is 20,000 (5,000 rows x 4 measures), and the page disables Import, telling the person to split the file, when the entries exceed it. Tested at 20,000 in 40 chunks.
- HM2: a refused chunk gives MetricsError 'partial' with err.written and a clear message. Tested with a 503 on the third append.
- HM3: documented in the card text and the module header, and tested. HM5: a non-numeric chunk gives 500. HM6: the 8 MB message and the privacy wording are fixed.
- HM4: existing values "72,4" and "8,400" are normalised by two anchored regexes, `^(-?\d{1,3}),(\d{3})$` and `^(-?\d+),(\d+)$`, which are linear (one anchor, no nested quantifiers). Nit, accepted: "8,400" written in a decimal-comma sheet meaning 8.4 is read as 8400, so at worst a file value of 8.4 is written again (a duplicate, no loss).
- HM7: an append spy counts the chunks and asserts RAW on each; the bad row is at index 900; the 8 MB cap is tested and checked to run before FileReader.
- For the template (passed on by the keeper as info): Pacific/Apia 2011-12-30, the day Samoa skipped, maps to 12-31.
