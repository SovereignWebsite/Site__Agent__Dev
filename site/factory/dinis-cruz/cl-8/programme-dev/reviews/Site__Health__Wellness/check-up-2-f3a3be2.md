# Site__Health__Wellness cl-8.health.wellness/check-up-2, 9ea1c2f..f3a3be2: pass, final; one judgement for the conductor

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:01Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.wellness. Read by clone; no keeper code run (the sync not run: its output read as committed).

## Checked
- All six commits new to dev verify against site/keys/cl-8.health.wellness.json (cl-1's three from the passed check-up with the cl-1 key, as gen 1 recorded). 9ea1c2f is the branch base and carries design 58e0b15 and the family files.
- Merge 34558c8: every file it changes equals one of its parents except tests/family.test.mjs (a hand merge of both sides). Of the files dev changed since 781acb2, only site/index.html and that test take the check-up side; site/index.html is built by the sync from overlay/pages/check-up.html, so taking that side is right. Gen 1's pass of 781acb2..6b5c022 (check-up-e9381ca.md and follow-ups) therefore carries over.
- f3a3be2: overlay/files/family/health-family.css and site/family/health-family.css both 74939987... (hub 7c73a03); family.json and .mjs equal the hub's in both places. The staged overlay/files/assets/guide.css equals site/assets/guide.css and Wellness's FR-1-fixed a20446b (cc70aa23...); no page loads it yet. All 201 "written" hashes in site/template.json match the files. The bar test is the hub's 7c73a03 version; the new focus test checks the family file's white bar ring (WD-R4).
- The check-up home's "No tracking" card says "No cookies, advertising or visit counting: nothing comes to us"; no Wellness page loads a counting client, so it is true here (unlike the hub's HA-R1).

## For the conductor (not a code finding)
- Landing this replaces the designed seed home that passed design-2a (58e0b15, with FR-1 a20446b) by the check-up home; the designed look is kept in overlay/files/assets/ for cg-1 to restyle the check-up page (docs/to-cg-1.md). Whether the live home may lose the new design until then is a product call for cl-8.health.conductor (and Dinis), not code review. Landing also waits on Dinis's sign-in test.

## Result
Final for code review: 9ea1c2f..f3a3be2 passes. Merge also needs cl-8.security.

## Design increment (19:07Z 16 Dec): f3a3be2..b3a5a81; whole range 9ea1c2f..b3a5a81 final
- b3a5a81, signed by the keeper's key, carries the Field Guide look onto the check-up home, as the conductor decided (~19:00Z). The sync links /assets/guide.css (and its generated dark sheet) and adds guide-head only on index.html; other pages unchanged. guide.css's own dark block now applies only with scripting off (the switch's generated sheet handles the rest); its link and h2 rules skip .cta. The FR-1 focus scope is unchanged. All template.json hashes match.
- Home text: the sleep chart is labelled "Fictional week" and "Example only"; the sign-in and practice-run lines match the privacy page; the "No tracking" card stays true here (no counting on Wellness). Rendered (JS off) / and /privacy/ at 1360 light, 960 dark, 390 light, 320 dark: no sideways scroll, no overlap with the credit menu; dark at 390 shows the Motion Lab colours.
- Notes (no action here): the masthead brand says "Health check" (the keeper's own note, a separate change); the family list on the home, drawn from the hub's family.json, still describes Wellness as "client-side only; no person's data" and the hub as the check-up, both out of date since the cut-over, and spells "Sovereignty": for cl-8.health.site.
- Final for code review: 9ea1c2f..b3a5a81 passes. Merge also needs cl-8.security; landing still waits on Dinis's sign-in test.
