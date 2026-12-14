# Review: Site__Health__MyKneeScore 8d5a2f6 (resume then grantDrive; show read errors), branch cl-1-health-mykneescore/resume-read on dev 8a5fec0

- Urgent: a live defect Dinis hit about 12:35Z (relayed). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:50Z, done myself from the v0.3 code (drive-store.mjs, store.mjs, G17 v0.10.0 token.mjs). I could not reproduce it.
- Verdict: **pass, safe to ship**. It does not prove the cause, but it makes the next occurrence tell us the cause.

## Answers to the keeper's questions
- Is grantDrive() needed after resume() before history()? No, not by the v0.3 code. history() runs open(false), which runs requireAccess(), needing only drive-store `user` (set by resume) and store.driveGranted (set by #signedIn from the token's scopes). It then runs store.refreshSpreadsheet(), which reads the config pointer from app data itself, then dataKey(false). With the access held, grantDrive({create:false}) asks Google nothing, but it adds reads (refreshSpreadsheet, loadKey, listResponses). It is harmless, and it fails early in resume(), so the header and the page agree.
- Is there a path where resume() succeeds but history() fails in a real browser? These are the ones I can see in the code:
  1. G17 resume() accepts a token with just over 60 s left (token.mjs:155). A read after it expires throws 401 "not signed in, or the session expired" (token.mjs:169).
  2. Google answers 401 to a token revoked elsewhere (for example "remove access" in the Google account, or a sign-out on another device with the same client). G17 then drops it (token.mjs:270).
  3. invalid_record from refreshSpreadsheet or dataKey: the config pointer or data key file changed or is malformed (store.mjs:878-880).
  4. forgetEarlierVersions() runs inside resume, not history; its failures are caught, so it is not this.
  The error code now shown on My area will tell which.
- Advice: keep the error code visible on the home page too (heroLine still swallows it). When the read fails after a resume, consider leaving the person signed in with the error shown, rather than returning null: returning null hides the cause again on pages that do not print it, and leaves the drive store holding a user that the page treats as signed out.

## Follow-up, 2026-12-14T12:45Z: 0519be6, pass
- If grantDrive() fails after a resume, the site signs out (drive-store signOut: forgetDevice, forgetIdentity, clear(), which is store.endSession, local only with no revoke) and keeps the error in resumeError. The home page (heroLine) and My area show the error with its code. Nothing is left half signed in. 29 tests pass.
- Signing out rather than staying signed in is a reasonable choice: cases (1) and (2) are dead tokens, and the kept entry is removed without revoking at Google, so a fresh Continue with Google is all it takes.

## Follow-up, 2026-12-14T12:52Z: rebased as 310d679..0a0d582 on 502262d, pass
- The site/ change in 502262d..0a0d582 is line-for-line the same as 8a5fec0..0519be6 (sorted line comparison). 32 tests pass.
