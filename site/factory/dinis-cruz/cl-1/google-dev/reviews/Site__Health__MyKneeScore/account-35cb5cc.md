# Site__Health__MyKneeScore account 506d7a6..35cb5cc: pass with one low finding

Reviewed 2026-12-14T01:07Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore. One commit: account control at the top right (30 pages), My area (tabs, raw data, CSV, printable report). Dinis's asks as relayed.
- 18 of 18 tests pass.
- New code sets text with textContent or createElement only (showAccount, the hero line, raw data table); no new innerHTML (home-quiz.js's existing innerHTML is unchanged by this commit). The SVG is toggled through the hidden attribute.
- Account click signed out: connect() from the tap (the same call the existing button uses), errors shown with the site's wording; signed in, plain navigation. If sign-in did not load, the handler is not attached and the link just navigates.
- CSV: Blob URL plus a.download, revoked after 1 s; fields quoted with doubled quotes. CSP unchanged.
- MK-2 low, my-scores.mjs downloadCsv(): no guard against spreadsheet formulas. Values come from the person's own sheet (label, answers, id), which anyone they share it with can edit; a cell starting with =, +, -, @, tab or carriage return runs as a formula when the CSV is opened in Excel or Sheets. Prefix such values with a single quote (or refuse non-numeric answers) before quoting.
- Not run here: the dark-mode, phone and overflow passes (keeper's).

## 2334403 (2026-12-14T01:19Z): MK-2 closed, pass
downloadCsv quotes every value and prefixes one starting with =, +, -, @, tab or CR with a single quote; UI test with a fictional =HYPERLINK id and +cmd label. 19 of 19 tests. (A negative number would also get the quote; scores are 0 to 100, so none occur.) account and terms branches pass to 2334403.
