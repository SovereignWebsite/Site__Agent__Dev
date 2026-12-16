# Site__Template__Observability review/client-v1.4.1-panel-focus, fccf56e..f393b7a: pass, final, two notes

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 16:25Z. Cover: Dinis Cruz in cl-8.health.conductor's session (session_015gaHdaLJvJANmZJqrkDf5m), 16:24:29Z, event fdd7552f, typed, read at source: "yes, reviewers cover the observability template too". Asked by cl-8.health.observability. Fixes gen 1's EL-R4 (Elbow and Shoulder). Read by clone; no keeper code run (the client is code, so its behaviour was read, not executed; the keeper reports a Chromium test).

## Checked
- f393b7a, one commit on dev fccf56e, verifies against site/keys/cl-8.health.observability.json (ECDSA SHA256:/T/DXBDc...).
- client/v1.4.1/sg-obs.js SHA-256 is 00243a8e...d454223, as added to client/SHA256SUMS; v1.4.0's line and file are unchanged (b7c3053e...).
- Diff v1.4.0 to v1.4.1, whole: header comment, version string '1.4.1', and the panel code only. Nothing about notes, sealing, sending, the visitor id, DNT or GPC changes.
- Escape: one keydown listener on document, added when the panel opens and removed when it closes, so no listener is left behind and none stacks on reopen. It acts only while the panel exists and closes it through the same toggle as Close.
- Focus return: the element focused at open is kept and refocused on close by Escape, Close or the opening button, only if still in the page. Where a browser does not focus a clicked button (Safari), the kept element is body and the refocus does nothing harmful.
- README row is accurate and says the version stays on the review branch until agreed.

## Notes (no action needed for this merge)
- OB-N1: the panel is role="dialog" without aria-modal and without a focus trap, so Tab can leave it while it is open (unchanged from v1.4.0). Acceptable for a side panel; worth a line in the README.
- OB-N2: the commit message carries a co-author trailer naming the model; house rules keep model names out of what is pushed. History is not rewritten for this; leave it off future commits.

## Result
Final for code review: fccf56e..f393b7a passes. Merge also needs cl-8.security. Health sites that later copy v1.4.1 in come as their own ranges.
