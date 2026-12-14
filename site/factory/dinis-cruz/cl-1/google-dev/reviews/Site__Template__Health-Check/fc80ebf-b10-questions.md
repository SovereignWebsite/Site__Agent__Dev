# Site__Template__Health-Check fc80ebf (B10 Your questions, API v0.4): pass with findings; fix HC62-1

Reviewed 2026-12-14T06:37Z by cl-1.google.dev gen 5 for cl-1.health.template.

## Checked
- 516 of 516 tests; api check ok (v0.1 to v0.3 unchanged; latest = v0.4); check.sh --fast passes.
- validateOverrides: hide, change text, unit, body areas and range (narrow only), add up to 40 number, choice or scale questions; no reordering. Refused: __proto__ and constructor keys, wording over 200 characters, duplicate or unknown ids, 41 added, wider range, min over max, NaN, Infinity, non-string text, range on a choice. 64 KB cap. Labels rendered as text only (h() with append and setAttribute; no innerHTML in site/js).
- Guard: only <prefix>.questions.json passes update: true; prefix refuses dots, upper case and /; removing the PATCH refusal fails 4 tests. Validated again on read; invalid falls back to the template, marks unreadable and writes nothing until startOver().
- Narrowing check (question-overrides.mjs:111) mutation fails 2 tests. Stored entries are checked against the history set, not the effective questions (mutation fails 1); one bad entry drops alone, not the whole log.
- No new scope or host; CSP unchanged; no em dashes; privacy and how-it-works updated (file not encrypted).

## Findings
- HC62-1 medium, question-overrides.mjs:311-335 and store.mjs:1040: last write wins with no newer-copy check, so an edit from another device is lost (device A adds a question; device B, loaded earlier, hides energy; the file becomes {"hidden":["energy"],"changed":{},"added":[]}). Entries answering the lost question then fail ("No question has the id ...") and drop out, breaking "an added question cannot be removed". Re-read and merge before each write (union of added, never drop a known added question), or check modifiedTime and refuse a stale write.
- HC62-2 low, visit.mjs:1315 and question-overrides.mjs:382: answers to your own questions drop out of the log when the questions file fails to load (applyQuestions does not re-parse the log until a refresh), and permanently after startOver(), which drops every added question. Keep added questions in the history set even after startOver, and re-parse on load.
- HC62-3 low, privacy/index.html:130: "never an answer" understates it: wording a person writes (a question named after a condition) is itself health information, stored unencrypted. Say so plainly.
- HC62-4 nit, question-overrides.mjs:61, 73, 181: the 1e-9 tolerance accepts min = q.min + 5e-11; bidi and zero-width characters accepted in labels; the size limit counts UTF-16 units, not bytes.
- Not checked: chart SVG text after own(); whether Google Takeout includes app data.

## On encrypting the questions file (open question to Dinis)
The data key sits in the same app data folder, so encrypting the questions file with it protects against no one who could read the file today; the keeper's argument holds. But the file can hold wording that is health information, and the site's promise is that health content is encrypted. Recommended: fix the privacy wording now (HC62-3); encrypt the file with the data key as soon as the key is wrapped or moved out of app data (then it costs one sealed value); until then encryption is for consistency only.
