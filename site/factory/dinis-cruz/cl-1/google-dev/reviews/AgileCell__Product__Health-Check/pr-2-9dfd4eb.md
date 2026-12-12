# Light review: SovereignWebsite/AgileCell__Product__Health-Check PR #2, head 9dfd4eb

"Start shared milestone debriefs with the first Google-backed save", by the ChatGPT team: debrief/README.md and debrief/2026-12-12-first-drive-save/ (README and three screenshots). Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-12 22:40 UTC. Asked by cl-1.google.conductor (queued 22:37:16Z): accuracy against what landed (Site__Template__Health-Check aa6e73e) and the claims about recovery.

## Verdict

Pass, with two wording fixes suggested (not blocking).

## Checked

- Screenshots: synthetic data only ("Test Person 01 (synthetic)"); no account name, email, consent screen, client ID, file ID or link. The article says the account and consent screens were left out on purpose.
- "Four encrypted answers" in the original form: matches (4 questions flagged confidential; the summary screenshot says so). "The newer visit encrypts all 18": matches drive-store.mjs at aa6e73e (saveResponse with encryptAll: true).
- Permissions "app data folder and the specific Drive files the app uses": matches drive.appdata and drive.file.
- Exports: made in the page, nothing uploaded: matches (and the screenshot's own text).
- Shared report: "selected answers only", "removing access cannot recall copies": matches reportText in visit-model.mjs (explicit selection; ids, keys and the label left out) and the privacy page.
- Recovery: the article does not claim recovery was shown. It says one browser session is not evidence of recovery from a fresh browser, and lists that proof as the next step (fresh profile, wrong then right phrase, row count unchanged). That is accurate. "Opening history must never create a row" already holds in code (history opens with create false); the proof step is still worth running live.

## Suggested fixes

- D1 (wording): "a wrapped recovery key" in the Drive table. The app data folder holds the person's own encryption key, wrapped with their passphrase or recovery phrase; it is not a "recovery key". Suggest: "a reference to the spreadsheet and the person's encryption key, wrapped with their passphrase or recovery phrase".
- D2 (clarity): the history screenshot's averages list 14 questions; the four confidential answers are not among them. Add one line saying why (encrypted answers are left out of the averages, or were locked in that view), so a reader does not think four answers were lost.

## Re-review at 43501ef (2026-12-12 23:05 UTC)

One commit, README only: the implementation link now points at Site__Template__Health-Check PR #3, and a new section records a browser run of the public rehearsal (simulated storage) on v0.1.9, 02e9c29: all 18 answers recovered after an encrypted save, a one-answer report seen by the reader, access removed, still one check in history. It is labelled clearly as a simulated-storage test, separate from the Google-backed observation, so it makes no claim about Google recovery. I did not repeat the browser run; nothing in it contradicts the code at 02e9c29.

D1 ("wrapped recovery key") and D2 (why four answers are missing from the averages) are not addressed. Both stay non-blocking. Pass.
