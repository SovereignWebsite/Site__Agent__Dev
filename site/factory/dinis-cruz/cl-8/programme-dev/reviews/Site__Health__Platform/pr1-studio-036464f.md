# Site__Health__Platform cl-1-health-platform/pr1-studio, 072870b..036464f: pass, one low finding

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 02:50Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.platform. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me.

## Checked
- Range a76e285, 036464f (14 files, +80); dev 2583dbe adds only two key files; merges cleanly.
- Signatures: both commits verify against site/keys/cl-1.health.platform.json.
- Full tools/check.sh at 036464f: 3 of 3 tests, build (14 pages), share check, quality, html-validate and axe (14 pages, light scheme) pass.
- Generated pages: tools/build_pages.py re-run in a scratch copy leaves site/ unchanged (byte-identical).
- No script on any page; CSP identical before and after on every changed page (default-src 'none', self only, no 'unsafe-inline').
- docs/to-cg-1.md: no secret, no private name; its checkable claims (PR #1 2b2299d, pages-v0.2 29967ca, Skeleton PR #11 fe3e471, seed CSP 6cddbbc, family roll-out 072870b, the clinicians anchor) hold. Commit messages match the diffs.

## Finding
- PL-R1 (low): tools/build_pages.py line 107 puts `{hero if path == '' else ''}` on a line of its own, so every page but the home page gains a blank line after its h1; 10 of the 14 changed files change only by that line. Harmless (valid HTML, checks pass) but noisy. Fix: append the conditional to the h1 line, or let hero carry its own newline.

## Not checked
- Dark-scheme colour contrast (axe ran in the light scheme only); github.com/signup answers 403 to checkers (already on dev).

## Result
Pass for merge; PL-R1 as a follow-up. Merge also needs cl-8.security.

## Addendum, 02:57Z: PL-R1 follow-up, cl-8.health.platform/pl-r1 036464f..cb4d6b9: pass
- pr1-studio landed as dev 0ddf686. cb4d6b9 verifies against cl-8.health.platform's key (site/keys on dev). build_pages.py now puts the hero after the h1 on the same line, with its own newline; the home page is unchanged (no diff) and the ten other pages lose the blank line. Re-running build_pages.py changes nothing; merges cleanly onto 0ddf686; check.sh --fast passes (3 of 3). PL-R1 closed.
