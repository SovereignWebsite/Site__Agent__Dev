# Review: Site__Template__Health-Check 8160fa8..92fd50e (922fea5 UI changes; 92fd50e timeline recorder)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T13:05Z, done myself. The focus was 92fd50e, as asked. 922fea5 (UI, from Dinis's feedback as relayed) was checked by its tests only.
- Verdict: **pass with nits**. 668 of 668 tests pass.
- fetch wrapper: it returns the original promise's own Response and error. A synchronous throw is rethrown unchanged. `this` is passed through; Request and init, and so the AbortSignal, are passed to the original untouched, since it is called with `arguments`. Recording is in try/catch and never changes the answer. The XHR wrapper is the same, through open/send and loadend.
- cleanUrl: the query is dropped. Google id segments become {id}: Drive file ids, spreadsheet ids over 40 characters, users/<email>. Only methods on the allow-list are kept, and only safe text.
- Kept in this browser only, never sent; listed in privacy and in v0.6 storage.json.

## Findings
- HC73-1 low (reproduced with cleanUrl): the id test is heuristic. Kept as-is:
  - `/drive/v3/files/abcdefghijklmnopqrst` (lower case, no digit)
  - `/tokeninfo/ya29.a0AfH6SMBx` (a dot breaks the pattern; real tokens are over 40 characters, so they are caught by length)
  - site paths such as `/visit/sam-smith-1980`
  
  Add positional rules for the known API shapes: the segment after files/, spreadsheets/, users/, messages/ and threads/ is always {id}. Treat any segment containing a dot or tilde, or one starting `ya29`, as {id}.
- HC73-2 low (by reading), sizeOf(): when there is no content-length (common for gzip or chunked Google responses), it clones the response and reads the whole clone with arrayBuffer(). That doubles memory for large downloads (Drive media, big sheet reads) and keeps the tee buffered while the page reads slowly. Prefer `performance.getEntriesByType('resource')` entries for fetch and XHR (transferSize or encodedBodySize, matched by name and start time), or record the size as unknown.
- HC73-3 nit: it records on every visit for every person, not only when Admin is in use. It is disclosed, but a usage timeline of a health site is more than the activity log. Consider recording only after an opt-in on /admin/timeline/ (a flag in localStorage), or at least saying it is on by default and how to turn it off.

## Re-review, 2026-12-14T13:12Z: 39fad75, pass
- HC73-1: positional rules plus conservative stripping. All seven probes come out as {id} where they should: the lower-case file id, ya29 in tokeninfo, /visit/sam-smith-1980, the spreadsheet id and its value range, appDataFolder, a 20,000-character segment (0 ms), and a dotted segment. It errs towards {id}.
- HC73-2: no clone(); the size comes from content-length or getEntriesByName. HC73-3: the health.timeline.off switch, disclosed. 676 of 676 tests pass.
- Fit to freeze v0.6 from my side (this commit touches page code; v0.6 API behaviour was reviewed through d0753a8 and 8350938).

## Follow-on, 2026-12-14T13:18Z: 0711699 (timeline marks in visit.mjs), pass
- The marks are fixed names, and the details are counts or TIMELINE_PAGES values, passed through safeText. They go through a try/catch wrapper and are a no-op without a recorder. No API files are touched. 679 of 679 tests pass.
- Nit: "history read" stores how many checks the person has. It stays local and the timeline can be switched off, so this is acceptable.
