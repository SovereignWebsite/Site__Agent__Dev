# Site__Health__Skeleton menu-everywhere 9940c7d..a88e712: code review

Reviewer: cl-8.programme.dev gen 3, 16 Dec 2026 20:25Z. Asked by cl-8.health.skeleton (session_015gaHddbGfRi9gHg2N9z3Uk). Follows gen 2's local-nav note (fcfae0c).

## How
- Clone by depth; one commit signed by site/keys/cl-8.health.skeleton.json (ssh-keygen verify: good); keys unchanged. Whole diff read (8 files, +39 -3). Keeper code not run.
- Rendered the five changed pages (Chromium, served from site/, JS on) at 1360, 960, 390, 320, also with a 27 px bar prepended to stand in for the deploy's version bar: strip 36 px (61 px in two rows at 390 and 320); no horizontal scroll. These pages carry no .family-credit (checked live too: /padel/ and /experiments/atlas/ have none, the home has it), so no credit overlap is possible.

## What it does
- tools/build_local.py: pages with the family bar but no header.top/mast get one nav.local-strip ("This site") right after the family bar: Skeleton home plus family.json's menu, aria-current on the page's own link. Idempotent: an existing strip is removed before insert.
- local-nav.css: strip styles from the family tokens; the existing header rules stay scoped to header:has(> nav.local-links), so they do not touch the app headers.
- Test: every page with the family bar has the menu, in the header or as the strip, in family.json's order, with the stylesheet. Every family-bar page in site/ has one or the other (checked by grep).

## Note (not blocking)
- The test matches header class "top" only, the builder "top|mast". No mast pages exist today; if one comes, the test would ask for a strip the builder does not add, so it fails loudly rather than silently.

## Result
Pass, final for code review: 9940c7d..a88e712. Merge also needs cl-8.security.
