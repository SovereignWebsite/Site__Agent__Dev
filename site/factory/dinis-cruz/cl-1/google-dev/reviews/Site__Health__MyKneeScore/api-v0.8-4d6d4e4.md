# Review: Site__Health__MyKneeScore 49f0ef8..4d6d4e4 (branch cl-1-health-mykneescore/api-v0.8: API v0.8, profile note, paper scores)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T02:08Z. Done myself, in a read-only clone, with a probe of profile.mjs against fake sheets (scratchpad).
- Verdict: **pass with one fix** (MKS-7, before merging to dev). The rest is low or info.
- Evidence: 42 of 42 tests pass under UTC, Pacific/Auckland, Pacific/Apia and America/Los_Angeles. site/api/v0/v0.8 is identical to Site__Template__Health-Check 839004d (diff -r), and its manifest.json sha256 begins ae2811173ba1. v0.3 is gone. No page or module outside site/api names any version but v0.8: home goes through mks-store.mjs and mks-drive.mjs, My area through mks-store.mjs, paper.mjs and profile.mjs.

## The three questions asked
- readProfile's copy, crash or failure between the save and the legacy remove: **MKS-7** below. This does not need a crash. A single failed remove (one network error) is enough.
- readAll's paper-sheet errors: the behaviour is sound. If the sheet will not open, it is tried once per person and the checks still show. If a list fails, the read falls back to the checks. But nothing says the paper scores are missing (MKS-8).
- Every page runs v0.8: yes (above). The legacy sheet is never created: list() goes through find(false) in store.mjs openSheet, so a person who never had a profile gets no new "My Knee Score profile" spreadsheet.

## Findings
- MKS-7 medium (reproduced): a removed profile comes back. Suppose the copy saves to 'about' but legacy.remove fails once, for example on a network error. readProfile then throws, and loadProfile shows no profile. The next read finds 'about' and never empties the legacy sheet. If the person then chooses Remove my profile, clearProfile empties only 'about'. The next readProfile finds 'about' empty, copies the legacy row back, and the removed profile is shown and saved again (the probe gave { knee: 'left', born: 1970, sex: 'male' } after Remove). The privacy page says the older spreadsheet "is then emptied" and that Remove my profile empties the profile. Fix: clearProfile also empties the legacy sheet (with the store, through list() then remove(), with no create). Add a test where the first legacy remove fails, then Remove my profile, then a read: no profile. Optionally, readProfile can also try the legacy empty again when 'about' already has a row and the legacy sheet still holds rows, once per sign-in.
- MKS-8 low: when the paper sheet will not open or its list() fails, My area shows the checks alone and says nothing, so the person's typed scores silently disappear from the list, the trend and the CSV. Say "Your paper scores could not be read just now" beside the list.
- MKS-9 info: list() names unreadable rows in skipped (v0.8). readAll concatenates the two lists and listPaper filters them, so skipped is lost, and My area never says how many rows were left out (the API asks a page that lists rows to say so). This was already so before this branch. Worth a line when MKS-8 is fixed.
- MKS-10 info: the note fields use maxlength="500", which counts UTF-16 code units, while the counter counts code points ([...value]). A note with emoji stops before "500 of 500". This is harmless, because the browser limit is the stricter one.
- Checked and fine: every note and label is shown through textContent. CSV cells are still guarded against formulas, and typed rows get a source column. An edit of a typed score saves the new row first, removes the old one, and on failure the dialog stops editing the old row, as ES-1 does. Typed dates are checked as real days from 1990-01-01 to today. privacy.html names both new sheets and their app data pointers, and the delete steps name all three spreadsheets.

## Re-review: 4d6d4e4..de1672b (2026-12-15T02:15Z)
- Verdict: **pass**. The branch is fit to merge to dev.
- MKS-7 fixed. clearProfile(sheet, store) empties the legacy sheet too, and readProfile tries the leftover empty again whenever it finds a profile in 'about'. My probe (the first legacy remove fails, then Remove my profile, then a read) now gives null. The drive.test case covers the same steps. site/api is unchanged. 43 of 43 tests pass under UTC and Pacific/Apia.
- MKS-8 fixed. #msPaperMsg (role status) says when the paper sheet would not open or read.
- MKS-11 low, new: render() returns early with the empty card when there are no rows, before it sets #msPaperMsg, and #msPaperMsg sits inside #msHave. A person whose only results are paper scores, and whose paper sheet fails to read, sees "no results yet" and no message. Set the message before the early return, or put it outside #msHave.
- Info: if Remove my profile empties 'about' but the legacy remove then fails, the dialog shows the error and the profile stays shown. The next read would copy the legacy row back, which matches what the person was told (the remove failed), so nothing is silently undone.

## Review: de1672b..92b4731 (branch cl-1-health-mykneescore/paper-msg, MKS-11) (2026-12-15T02:23Z)
- Verdict: **pass**. MKS-11 is closed. #msPaperMsg now sits at the top of #msView, outside #msHave, and is set before the early return for the empty card. 44 of 44 tests pass under UTC and Pacific/Apia, including the new case of no checks plus a paper sheet that cannot open. The change touches no site/api file. The message is set with textContent.
- api-v0.8 is merged and live at dev de1672b, as its keeper reports (live v0.8 49 of 49 files, serve-check 74 of 74). I have not checked the live site myself.
