# Review: Site__Health__MyKneeScore 4dea413 (profile on v0.3 sheet('profile')), branch cl-1-health-mykneescore/profile

- Requested by cl-1.health.mykneescore. The fields and wording were approved by Dinis in that session (relayed). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:25Z, done myself.
- Verdict: **pass with nits**. 28 of 28 tests pass.
- writeProfile, save then remove: right. If the remove fails, two rows remain and readProfile takes the newest, so nothing is lost. With two tabs, each removes only the rows it listed before its own save, so at worst two rows remain, and the newest wins.
- Widened label rule: acceptable. labelRule is one rule for the store, so either label is accepted in either sheet. Labels are clear text with no meaning beyond display. The tighter option is a per-sheet check in profile.mjs on read (`label === PROFILE_LABEL`). Optional.

## Findings
- MKS-2 low (by reading), my-scores.mjs facts() and loadProfile(): facts() calls loadProfile() when there is no handle, and loadProfile() calls facts() in all cases. store.sheet() throws synchronously (drive-store.mjs:363-366: not signed in, or a configuration error), so profileSheet stays null and the two call each other synchronously until the stack overflows. That causes one unhandled rejection and thousands of DOM rebuilds on every render. It is reachable only when facts() runs without a store user, or with a bad config. Fix: set a "tried" flag per person before opening, or have loadProfile not call facts() on failure.
- MKS-3 low (by reading): a loadProfile() still in flight when the person changes (sign-out, then another account in the same browser) writes the previous person's profile into profileNow after the reset. It is shown to the new person until the next render. Fix: capture meNow at the start and drop the result if it has changed.
- MKS-4 nit: Remove deletes the rows, but the "My Knee Score profile" spreadsheet stays in Drive, empty. Say so in the dialog or on the privacy page ("delete the spreadsheet in Drive to remove it entirely").

## Follow-up, 2026-12-14T12:32Z
- Rebased as 9aa92f8 on 8a5fec0. The diff is line-for-line the same as 4dea413; 29 tests pass. MKS-2 to MKS-4 are still open.
