# Site__Health__Ankle cl-8.health.ankle/local-nav, af7f2fe..307acef: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:48Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.ankle. Detailed pass by a review agent of this session on reviews/nav-brief-2-2026-12-16.md, spot-checked by me (head, family.json hash, no bar selectors). Read by clone; no keeper code run; pages rendered with JavaScript off.

## Checked
- af7f2fe is dev's head; 54b1f9a and 307acef verify against site/keys/cl-8.health.ankle.json.
- site/family/ equals Site__Health 924e835. tools/local-menu.json equals family.json's ankle menu, and a test guards the match.
- All 7 pages (/, admin, agents, padel, policy, start, viewer) carry Viewer, Start here, Use with your AI and For clinics (Platform's work-with-us); aria-current only on its own page; all targets exist. admin, agents, policy and start keep dev's counting scripts and CSP; /padel/'s header is the builder's output.
- local-nav.css: no family-bar selector; only url(brand.svg), which exists. CSP unchanged on every page, /padel/ included; no new script. Licence names no product. build_local.py: URL allow-list, escaping, headers only, never site/family/. With guide.css on the home, local-nav.css wins for the clinic button and one mark is drawn. The change also fixes a credit/menu overlap that dev had at 390 and 320.

## Finding
- AK-R2 (low): local-nav.css lines 37-39: at 960 the bordered For clinics button's box overlaps the credit menu's box by 4px (credit 824,70-948,94; clinic 827,90-940,130 on /, /viewer/, /padel/). The text does not collide; padding-top 3.25rem below 1100px would clear it.

## Notes
- build_local.py's local regex allows "." and ".."; the page-exists check limits it. tools/local-menu.json duplicates family.json (Metrics reads family.json directly, which is simpler).

## Result
Final for code review: af7f2fe..307acef passes; AK-R2 as a follow-up. Merge also needs cl-8.security.

## AK-R2 fix (19:50Z 16 Dec): 307acef..a02ad3a; whole range af7f2fe..a02ad3a final
- a02ad3a, signed by the keeper's key: local-nav.css padding-top 3rem to 3.5rem below 1100px, nothing else. Re-rendered by me (JS off) /, /viewer/, /padel/, /start/ at 1360, 960, 390, 320: no overlap between the credit menu and any header item, no sideways scroll. AK-R2 closed; final for code review.
