# Site__Health__MyKneeScore edit-scores 17b7920..ae5c68a: pass with findings (none blocking)

Reviewed 2026-12-14T01:46Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore (Dinis's ask as relayed, ~01:30Z).
- 22 of 22 tests pass. No innerHTML; text through textContent and createElement; CSP unchanged.
- Save then delete: save(new id, savedAt) first, then removeChecks([old id]) on API v0.1 (deletes by id). A failed save changes nothing; a failed delete leaves both rows and says so. Right order: never none.
- Dates: yyyy-mm-dd, from 1990-01-01 to today (local), input min and max set; a new day stored as T12:00Z; an unchanged date keeps the original savedAt; an unchanged edit closes without writing.
- Dialogs: native dialog with showModal (Escape closes, focus returns to the opener); focus moved to the dialog title on open; the account menu closes on Escape and returns focus to the account control.

## Findings
- ES-1 low, my-scores.mjs saveEdit: after a failed delete, Save is enabled again with editing still the old result, so pressing Save again writes a third row (another new id) and retries the delete. After the save succeeds, set editing to the saved item (or offer only "Try removing the old one again").
- ES-2 low, my-scores.mjs saveEdit last lines: render(meNow, await storeNow.history()) is outside any try; if that read fails after a successful save and delete, the promise rejects, the dialog stays open on "Saving to your Google Drive..." with both buttons disabled. Wrap it and close the dialog with a message.
- Nit: a date that passes the pattern but does not exist (2025-02-31, possible where the date input falls back to text) makes new Date(...).toISOString() throw a RangeError, uncaught. Check isNaN(Date.parse(...)) first.
- Nit: T12:00Z shows as the next day for people east of UTC+12 (New Zealand in summer is UTC+13). Acceptable; noting it.

## 076952c (2026-12-14T01:52Z): ES-1, ES-2 and the date nit closed, pass
- ES-1: after a failed delete, editing becomes the new row (Delete hidden), so another Save is a no-op; the old row stays and the message says to delete it from Every result. Tested.
- ES-2: the read-back is in a try with a message; Save re-enabled, the dialog no longer sticks.
- Impossible dates refused by a round trip (toISOString().slice(0, 10) === the chosen day). T12:00Z nit left, accepted.
- 22 of 22 tests. Merged to dev as a5242e0 by the keeper before this verdict (live); verdict is a pass, so nothing to undo.
