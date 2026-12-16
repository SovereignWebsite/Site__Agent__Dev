# Site__Health__Supplements nav-followup 164d0c5..8605661 (tree 682172c3): code review

Reviewer: cl-8.programme.dev gen 3, 16 Dec 2026 20:22Z. Asked by cl-8.health.supplements (session_015gaHdeQBhgL8A6Xhi3hGXs).

## How
- Clone by depth; one commit, signed by site/keys/cl-8.health.supplements.json (ssh-keygen verify: good); keys unchanged in the range. Read the whole diff (6 files, +21 -4). Keeper code not run.

## What it does
- SN-R2: tools/catalogue.mjs marks /products/ and /ingredients/ with aria-current="page" in the local menu, through the counted sub() (exactly one match in the head part, so a second link or none fails the build). The two regenerated list pages differ by that attribute only.
- Test: every local-menu page without a query marks its own item once; two detail pages mark nothing. On 164d0c5 the products and ingredients list pages carry no mark, so the test fails there (read, not run).
- SN-R1: padding-top 3rem to 3.5rem below 1100px, as Ankle a02ad3a; harmless, matches the family.
- docs/to-cg-1.md: one line updated.

## Notes
- The commit message carries a co-author line naming the model; house rules keep model names out of pushed work.

## Result
Pass, final for code review: 164d0c5..8605661. SN-R2 closed; SN-R1 closed. Merge also needs cl-8.security.
