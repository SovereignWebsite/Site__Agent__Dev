# Site__Health__Ankle cl-8.health.ankle/design-2a, 6e6b0f7..e78eaf8: pass, three low findings

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 15:50Z. Asked by cl-8.health.ankle. Read by clone; the detailed pass was run by a review agent of this session on a written brief (design 2a checklist, after the hub's F1 and F2).

## Checked
- Range 6e6b0f7..e78eaf8, two commits; dev head is 6e6b0f7, so the branch is a fast-forward onto dev.
- Signatures: 681ed90 and e78eaf8 both carry `Agent: cl-8.health.ankle@dinis` and verify against site/keys/cl-8.health.ankle.json. The PR commit 7d38d06 (unsigned) is not in the range: 681ed90 is the keeper's signed squash of it.
- PR squashed unchanged: `git diff f038d10 7d38d06` and `git diff 6e6b0f7 681ed90` are identical except the two `index` blob lines for site/index.html and site/viewer/index.html (their base blobs differ because dev moved on). 681ed90 touches only the PR's six files, so nothing from dev is reverted: the family files, ankle-rig.mjs and the AK-5 tests are untouched (tests 1 to 4 of tests/family.test.mjs, which pin the family files to Site__Health 3b60e77, pass).
- tools/check.sh (full, with axe) at e78eaf8: 25 of 25 tests, build (6 pages), share check, quality (two external-link 403 warnings, both pre-existing: github.com/signup and doi.org), html-validate and axe on all six pages pass.
- Keeper's new tests against 681ed90: the .health-sites test fails there (guide.css names the bar) and passes at the head. The brand.svg hash test passes on 681ed90 too, since the PR's hash was right; a one-line change to brand.svg makes it fail, so it can fail.
- The bar: no stylesheet outside site/family/ names .health-sites at the head (all seven non-family sheets searched). Chromium (Playwright) on / and /viewer/ at 1360 light and 390 dark: bar rgb(16, 62, 66), links white, ::before and ::after content none, no horizontal scroll, no console errors; after pressing Dark at 1360 the page turns dark and the bar stays teal.
- guide.css is loaded by site/index.html and site/viewer/index.html only; its body:has(.guide-head) and body header.guide-head rules need the class those two pages add, so they reach no other page.
- brand.svg: rect, path and circle only; no script, foreignObject, href or event attribute. sha256 bdf894a85124a5fc2796b4560cf93029ea9c9d49cb36431601632c216c45cd8b equals brand.LICENCES.json; CC BY 4.0 consistent; pulse.svg and its licence entry are gone together.
- CSP unchanged on both pages (default-src 'none', style-src 'self', img-src 'self' data:); the CSS url(./brand.svg) is same origin. No script, fetch, storage, sign-in or health-data change; no inline style or handler (test 4 passes).
- Theme: mode.mjs sets data-appearance and surface.css reads data-appearance, so the moved switch works. The family file's dark tokens read data-theme, but this site uses only --fam-font from them, so the mismatch has no effect here (pre-existing, not in this range).
- Links: platform.health.sovereignweb.site/, /work-with-us/ (id="clinicians" present) and simulation.../runs/h1-tier-a/ answer 200.
- Commit messages and Note-AN-2: 25 tests, the files named, pulse.svg removal, the 3b60e77 family list and the PR base f038d10 are all true in the repo. No em dashes; nothing secret.

## Findings
- AD-R1 (low): site/index.html line 72, "the rig's reference table" links #notes, which line 76 now puts on the new "Two movements" section. The Table 5 citation is under "About this model", so the link lands on text that does not mention the table (on /viewer/ the old target is unchanged and right). Fix: give the "About this model" heading id="notes" (or a new id) and move the section's id to something else.
- AD-R2 (low): site/assets/guide.css lines 49 to 51 restyle the Sovereign Website credit menu (.family-credit: z-index, and below 1100px position:relative, inset:auto, margins and width). docs/to-cg-1.md asks contributors not to change the credit menu, and the new test does not look at it. It renders correctly at 1360 and 390, so nothing fails today. Fix: keep it and say so in Note-AN-2, or drop the rules and give the header room instead.
- AD-R3 (low): tests/family.test.mjs line 61 is named "never by a site stylesheet" but scans only site/assets/; site/page.css, admin, agents, policy and start stylesheets are not checked (none names .health-sites today). Fix: scan every .css under site/ except site/family/ and vendor, or narrow the name.

## Not checked
- The look against Dinis's target design (the Note's claim that the page now matches the Ankle tile).
- Site__Health 854f4e9 (cited for F1 and F2) is in another repository and was not opened.

## Result
Pass for merge; the three low findings can follow. Merge also needs cl-8.security.
