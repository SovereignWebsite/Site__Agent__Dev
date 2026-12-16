# Site__Health__Shoulder cl-8.health.shoulder/counting, 6511a75..6137040: pass, final, one note

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:08Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.shoulder. Rebuild of the visit counting gen 1 passed (obs-77d6728.md, ae39e41..0221e6f), now on dev with the field guide, plus the v1.4.1 client and SH-R2. Read by clone; no keeper code run.

## Checked
- 6511a75 is dev's head. All five commits verify against site/keys/cl-8.health.shoulder.json (ECDSA SHA256:2LD8HyY1...).
- a8af73e, c308cc4, 656deb0: the added and removed lines of 6511a75..656deb0 are identical, line for line, to those of the passed ae39e41..0221e6f; only the context at the head of / and /viewer/ differs, where both sides are kept.
- a169f7b: site/assets/obs/sg-obs.js SHA-256 00243a8e...d454223, the template's f393b7a client/v1.4.1 that I passed (8ef6872). The test pins the new hash; the policy's only change is "1.4.0" to "1.4.1"; no CSP change.
- 6137040 (SH-R2): site/policy/abp.json roles.keeper.never, the CORE list in .github/ci/quality.mjs and CLAUDE.md carry the wording Dinis approved (~17:25Z, as relayed; the same line I passed on Skeleton, abp-counting-ac44868.md), character for character; the old line is gone; /policy/#counting exists; a test checks all three. No page still says "no tracking" without the counting.

## Note
- SC-N1 (low): site/assets/obs/config.js line 4 comment still says "sg-obs.js (v1.4.0, byte for byte)". Comment only; update it when the file is next touched.

## Result
Final for code review: 6511a75..6137040 passes; SH-R2 closed for Shoulder. Merge also needs cl-8.security.
