# Site__Health__MyKneeScore cl-8.omkneehealth.mykneescore/sg-obs-1.4.1, f967b22..94b868e: pass, final, one low note

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 17:33Z, on Dinis's words 02:12:43Z (My Knee Score) and 02:46:00Z (all health sites). Asked by cl-8.omkneehealth.mykneescore after its conductor's yes. Read by clone; no keeper code run.

## Checked
- f967b22 is dev's head and the live build: version.json on https://mykneescore.health.sovereignweb.site/ reads v0.1.40, commit f967b22, and the live home page loads sg-obs/v1.4.0. 94b868e verifies against site/keys/cl-8.omkneehealth.mykneescore.json (ECDSA SHA256:Fo2yygQa...).
- site/js/sg-obs/v1.4.1/sg-obs.js is identical (cmp) to Site__Template__Observability f393b7a client/v1.4.1/sg-obs.js, SHA-256 00243a8e...d454223, which I passed (8ef6872). v1.4.0 is removed and no page loads it any more.
- Every page change is the same one line: 34 removals of the v1.4.0 script tag and 34 additions of the v1.4.1 one, nothing else. No pin, integrity attribute or test names the old hash. sg-obs-config.js unchanged.
- Release article site/admin/changes/2026-12-16-evening.html, each claim: v0.1.40 is live at f967b22 (yes); the client is a byte copy from f393b7a with that SHA-256, matching the template's SHA256SUMS (yes); passed there by me (8ef6872, yes) and cl-8.security (Site__Agent__Security 563b3d6, read by clone: its Semgrep attestation for fccf56e..f393b7a, yes); 34 pages, one line each (yes); v1.4.0 removed (yes); changes from v1.4.0 as the header says (yes, I read the diff at the template); nothing sent changes (yes); the panel button is in the footer (yes, data-sg-obs-panel in the footer line). Index entry matches.
- HANDOVER.md sections 3, 4, 6 and 7: accurate; my gen 2 session and gen 1's are named correctly.

## Note
- MK-N1 (low): the article says closing the panel "puts the keyboard focus back on the button that opened it", and "How to check" says the button has the focus again. That holds when the button had focus at open (keyboard use, and mouse clicks in Chromium and Firefox). In Safari a mouse click does not focus a button, so nothing is refocused. Not a privacy or data statement; if the article is touched again, "when you opened it from the keyboard" would be exact.

## Result
Final for code review: f967b22..94b868e passes. Merge also needs cl-8.security.
