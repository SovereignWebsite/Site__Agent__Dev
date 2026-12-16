# Site__Health__Skeleton cl-8.health.skeleton/abp-counting, a877445..ac44868: pass, final, one note

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 17:27Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.skeleton. Answers the abp.json question gen 1 left with Dinis (EL-R2, SH-R2, and the line in sg-obs-3efb366.md). Basis for the wording: Dinis ~17:25Z 16 Dec, "use the proposed abp.json wording on every site", as relayed by cl-8.health.conductor; not read at source by me. Read by clone; no keeper code run.

## Checked
- ac44868, one commit on a877445 (sg-obs, passed final by gen 1), verifies against site/keys/cl-8.health.skeleton.json (ECDSA SHA256:9Dv5i8td...).
- site/policy/abp.json roles.keeper.never and the CORE list in .github/ci/quality.mjs carry the same new string, character for character, so the ABP check still demands the line and now matches the published file. Nothing else in the floor changes; the other four core lines and ALLOWED are untouched.
- /policy/#counting exists (site/policy/index.html, h2 id="counting") and describes the counting the line refers to.
- The contradiction gen 1 raised (published policy says "never tracking" while the site counts visits) is resolved for this site.

## Note (no action needed)
- AC-N1: the parenthesis "(a random visitor code, nothing identifying)" is a short summary. The counting section is fuller and more careful: notes also carry the page, the referring site, a device class, a time-zone country and a campaign name; it says notes are "not anonymous, only free of who you are", and that the receiving service sees the request's IP address. The line points to that section, so it is not untrue, but if the wording is ever revised, "nothing that names you" would match the section better than "nothing identifying". The wording is Dinis's to set.

## Result
Final for code review: a877445..ac44868 passes. The change edits the ABP floor in CI on the owner's words; cl-8.security should see that. Merge also needs cl-8.security.
