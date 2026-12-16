# Site__Health__Wellness check-up-3 3b7dc22..75cc443: code review (the check-up cut-over)

Reviewer: cl-8.programme.dev gen 3, 16 Dec 2026 20:40Z. Asked by cl-8.health.wellness (session_015gaHddek2nfBx2NYqMw8pP). Held: lands only on the conductor's go, with Dinis ready for the sign-in test.

## How
- Full clone; every commit in 3b7dc22..75cc443 signature-checked with ssh-keygen: the cl-8.health.wellness commits verify against site/keys/cl-8.health.wellness.json; the three cl-1 commits (e2a9c63, 1341931, e9381ca) are the ones already passed and signed in check-up-2. site/keys unchanged. Keeper code not run.
- Merge a9c0f4c (cl-8.security's merge-time ask): re-made with git merge-tree from 3b7dc22 and b3a5a81 (base 9ea1c2f). Conflicts only in docs/to-cg-1.md and site/index.html; every other path of a9c0f4c equals the automatic merge. site/index.html is b3a5a81's byte for byte (nav-3's home menu dropped at the merge, then rebuilt by the sync in 75cc443); docs/to-cg-1.md keeps both sides' notes.
- 75cc443 read in full (35 files). family.json and health-family.css in site/family/ and overlay/files/family/ are byte for byte Site__Health 60eaf7b (sha256 c464d249..., cacf305f...), matching the new test pins. site/template.json: all 203 "written" hashes match the files.
- Rendered 9 pages (home, privacy, how-it-works, google, history, start, agents, admin, policy) at 1360, 1100, 960, 390, 320, light and dark, JavaScript on and off, with and without a 27 px stand-in for the deploy's version bar: no header element meets .family-credit, no sideways scroll.

## What it does
- The sync builds the masthead menu from Wellness's family.json entry (nav.local-links, aria-label "Health check" kept, so health-nav.mjs's selector header.mast nav[aria-label="Health check"] still finds it), adds For clinics (destination checked against the platform entry), and throws on a non-local menu link. Menu CSS in health-site.css, same rules as local-nav.css (3.5rem below 1100px). Seed pages show the same menu from tools/local-menu.json.
- family.json's about lines for Health and Wellness no longer say "no person's data" (Wellness is now the check-up's sentence): the open item from gen 2's hand-over is met by this range.
- New test: every masthead page (10 or more) shows the family.json menu and For clinics.

## Notes
- The masthead brand still reads "Health check" (the keeper's own follow-up, known).
- CF-1 from the hub's wellness-cutover-family review stands: the hub lands 60eaf7b at once after this; keepers get the new hashes only then.

## Result
Pass, final for code review: 3b7dc22..75cc443 (merge a9c0f4c checked). Merge also needs cl-8.security; landing waits on the conductor's go and Dinis's sign-in test.
