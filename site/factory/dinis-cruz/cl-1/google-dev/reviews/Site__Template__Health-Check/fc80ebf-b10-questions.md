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

## c697189 (HC62 fixes) (2026-12-14T06:57Z): pass with findings; HC62-1 to HC62-4 closed
- 528 of 528 tests; api check ok; check.sh --fast passes.
- HC62-1 rerun on the fake Google with two stores and controllers: A adds a question, B (loaded earlier) hides energy: the file holds both. Same own question edited on two devices: B gets changed_elsewhere with a reload message (not silent). The fake sets modifiedTime on create and PATCH; with none returned, writes go unchecked but merge-before-save still keeps A's question. Mutations caught: merge-before-save (14 tests fail), put-back of known own questions (2), the expect check (1).
- HC62-2: lenient read only for my- ids (48 characters at most) not among known questions; sleep_hours 999, mystery and my-<script> still refused; values finite up to 1e9 or a choice slug; rendered as text.
- HC62-4: exact step arithmetic (0 to 0.3 in 0.1 accepted, 0.35 refused); U+200B, U+200E, U+202E, U+2067, U+FEFF refused; 64 KB cap in UTF-8 bytes. HC62-3: privacy now says written wording can itself say something about health and is stored unencrypted.
- No em dashes; CSP, scopes and hosts unchanged.

### New
- HC63-1 low, site/api/v0/v0.4/store.mjs:1066-1068: the version check and the write are two steps, so two saves at the same instant both pass: two first writes create two files (the newer, holding B's question, is never read), and with a file present A's question is overwritten; both devices show saved. Each device puts its question back only on its next save; a reload before then loses the definition (answers show as "Your own question (id)"). After each write, read back and check this page's changes are present; if not, merge and write once more.
- HC63-2 nit, question-overrides.mjs:83: still accepted: U+061C, U+2060 to U+2064, U+00AD, U+180E. Use a broader class (for example \p{Cf}).

## 95b9005 (2026-12-14T07:00Z): HC63-1 and HC63-2 closed, pass
- HC63-1: after each write the controller reads back and compares, per touched id, what this page wrote (carries()); if missing, merges and writes again, at most three tries; a test races another device's whole-file write between write and read-back and fails without the fix (keeper's claim; the test is present).
- HC63-2: HIDDEN_CHARS is /[\p{Cf}\u180e]/u; checked here: U+00AD, U+061C, U+2060, U+2064, U+180E, U+200B, U+202E, U+FEFF all refused.
- 530 of 530 tests; api check ok.
