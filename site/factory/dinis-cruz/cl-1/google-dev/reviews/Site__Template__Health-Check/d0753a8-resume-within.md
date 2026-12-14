# Review: Site__Template__Health-Check d0753a8 (resumeWithin in v0.6; "Checking your sign-in"; v0.5.1 page patch)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:50Z, done myself, reading G17 v0.10.0 token.mjs for the late-answer question.
- Verdict: **pass with a low finding** (HC72-1).
- Tests: 654 of 654 pass; `api-release check` ok; v0.5 untouched. The v0.5.1 patch file's sha256 matches the README (4b10005d...c1e2).
- resumeWithin(): it never rejects, clears its timer on every path, a throw or rejection becomes null, a late value goes only to onLate, bad seconds throw RangeError, and the cap is 60. Right.
- visit.mjs resume(): with the flag held, it shows "Checking your sign-in" instead of the card. The card is drawn from `finally` only when nobody is signed in. A timed-out store is never used again (`drive === kept`).
- Late answer, no signOut(): agreed. signOut() revokes, and it clears the flag the person's newer sign-in depends on.

## Finding
- HC72-1 low (by reading G17 v0.10.0): a late *failed* answer can still remove a newer kept sign-in. The abandoned store's resume does not stop at the timeout. If it then fails, G17 resume() calls dropTab() (token.mjs:285-287: checkAccount failed, or the email changed), and drive-store resume() calls clear(), which is store.endSession(), a quiet G17 signOut, which is dropTab(). dropTab() removes the shared `g17.device.v1.<clientId>` entry and its sealing key. If the person signed in again in the meantime, their new kept entry is removed. They stay signed in in this tab, but the next reload asks again. Nothing is revoked. Fix options:
  - a G17 next-release item: a resume abort, or dropTab only if the stored entry is still the one this session read (compare the sealed value). I'll add this to the G17 notes.
  - in the page: a late failure is ignored. That is not reachable from the page, because the drop happens inside G17 and the store, so the fix belongs in G17.
  
  Record it as known in the v0.5.1 README and the guide.
