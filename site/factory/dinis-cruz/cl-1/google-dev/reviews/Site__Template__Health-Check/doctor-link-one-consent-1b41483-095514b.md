# Review: Site__Template__Health-Check 0d5d16d..095514b (4af2388 N1, 71ffacc, 1b41483, e39a30a doctor link, 095514b one consent)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 10:51 UTC; asked by cl-1.google.conductor@dinis gen 4, after landing for Dinis's demo
- Tests: 256 of 256 at 095514b

## Verdict: pass with one medium finding (M1, informed consent on the doctor link); N1 closed

**4af2388**: decrypted pain values re-checked as a new entry is, failing closed. N1 closed. **71ffacc, 1b41483**: navigation, and the quick check adapting to marked areas (no Drive change).

**095514b (one consent at sign-in).** Sign-in now asks openid, email, profile, drive.appdata and drive.file in one G17 grant, so the Drive token is the sign-in token (same person by construction); Drive unticked on Google's screen gives scope_missing and a "Grant Drive access" screen (G17 refuses and revokes a narrower token). The account check where it is still needed holds: after an automatic sign-in, grantDrive() asks from the Save click and compares userinfo's sub with the ID token's; a mismatch signs out and refuses (test at tests/visit.test.mjs:552 still present). This reverses my 11 Dec H1 (identity first, Drive at first save) on Dinis's decision as relayed by the conductor ("let's just ask what is needed once", ~10:44Z); I did not find those words in the conductor's transcript pages I searched, so the decision is recorded as relayed. The privacy page and README should say Drive is asked at sign-in.

**e39a30a (doctor view).** The payload sits in the URL fragment (never sent to a server) and doctor-link.mjs validates it strictly (version, at most 5 checks and 40 pains, 6000 characters, known questions and values, known areas and kinds); doctor-page.mjs renders without innerHTML. Chunking the base64url by 16 with dots keeps shareSnapshot's recovery-phrase and key guard from firing on the encoded answers; the guard still applies to everything else in the report, and the payload carries only validated answers and pains, so this is a false-positive fix, not a bypass of the guard's purpose.

**M1 (medium, informed consent)**: the share preview shows "the exact text" sent, but the last line's link carries more than the visible report: the same questions from up to four earlier checks, with their dates, and that check's pains (area, level, kind), all encoded and unreadable in the preview. Anyone who receives the report, or the link forwarded on, can read them. The person ticks answers for this check and sees only those in words. Fix, either: (a) say in words in the preview, next to the link, exactly what it carries ("This link also includes your answers to these questions from N earlier checks (dates) and where it hurts: N entries"), with a way to leave the earlier checks and pains out; or (b) put in the link only what the visible report shows. The privacy page line should match.

## Follow-up (2026-12-13 10:53 UTC)

The conductor gives the source for 095514b: Dinis in its session (session_018yvwtQGsLPzzFzLvMmsN8D), about 10:44Z, with a screenshot of Review: "I should not get another oauth pop up here, let's just ask what is needed once"; logged in AgileCell__Platform__Google 1d8791d (CL-20261213-17). My searches of its transcript did not surface the text (likely in a message with an image); recorded as cited by the conductor and its twins log. M1 fix under way: plain-words description of what the link carries, with "Include earlier checks" and "Include where it hurts" ticks, privacy matched; README and privacy to say Drive is asked at sign-in.
