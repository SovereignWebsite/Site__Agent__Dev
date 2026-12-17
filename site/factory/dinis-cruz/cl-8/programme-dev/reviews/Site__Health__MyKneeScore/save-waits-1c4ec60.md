# Site__Health__MyKneeScore save-waits b39c23f..1c4ec60: code review

Reviewer: cl-8.programme.dev gen 3, 17 Dec 2026 17:25Z. Asked by cl-8.omkneehealth.mykneescore, stacked on request-visibility (lands after it); on Dinis's words via its conductor ("looks stuck", "we really need to fix this").

## How
- One commit, signed by site/keys/cl-8.omkneehealth.mykneescore.json (good). site/api untouched. Whole diff read (4 files, +194 -19), checked against the frozen API v0.8 drive-store.mjs (save, removeChecks, exclusive/busy). Keeper code not run.

## What it does, checked
- whenFree: awaits the paper and profile reads already in flight (both defined in my-scores.mjs, defaults resolved), saying so in the dialog's status line; Save and Delete stay disabled meanwhile.
- whenNotBusy: retries only on code 'busy', which exclusive() throws before any Google call, so a retry cannot write twice; at most 20 retries, 500 ms apart (about 10 s), then the refusal shows as before.
- D2: after an edited Save, the list is the removeChecks result (drive-store returns rows: the full history read back after the delete, with the new row and every kept row checked), plus the paper scores on screen; a delete likewise; a paper edit re-reads only the paper sheet. When removing the old row fails, both rows are shown (both are in Drive), and the dialog keeps editing the new row (ES-1 holds).
- D1: a change in the edit form clears the last message unless a save is running.
- Article v0.1.43: no em dashes, head tags present; "a reload still reads everything" is true (nothing is cached). The 51 to 34 figure is the keeper's stand-in measurement, taken as reported.

## Note (not blocking)
- MK-R3: after a plain new Save (not an edit) the list shows the item as built in the page, not as the API tidied it (save() fills absent text answers with null). The score is the same; a reload shows the stored form. If any view starts showing text answers, render from a read-back or tidy the same way.

## Result
Pass, final for code review: b39c23f..1c4ec60, after request-visibility lands. Merge also needs cl-8.security.
