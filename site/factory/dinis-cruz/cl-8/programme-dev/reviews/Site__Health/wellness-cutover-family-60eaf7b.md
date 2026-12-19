# Site__Health cl-8.health.site/wellness-cutover-family, 924e835..60eaf7b: pass, final, on one condition (held)

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 19:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. 96ba7c6 by a review agent of this session on reviews/nav-brief-2026-12-16.md, spot-checked by me; 96ba7c6..60eaf7b checked by me. Read by clone; no keeper code run.

## Checked
- 96ba7c6 and 60eaf7b verify against site/keys/cl-8.health.site.json. Both family.json copies identical (c464d249...). Against 924e835 only Wellness's menu and the Health and Wellness "about" lines change. All template.json hashes match (202 at 96ba7c6; all at 60eaf7b). site/index.html's family list carries the new lines.
- Health's new about line equals the hub home's meta description; Wellness's equals the meta description of Wellness check-up-2 (b3a5a81).
- 60eaf7b: four comment lines drop a product name in the family and hub stylesheets (health-family.css becomes cacf305f...).

## Condition (from the content, already in the commit's HOLD)
- CF-1: the new Wellness line ("your record in your own Google Drive") and Wellness's new menu (/google/, /how-it-works/) are true only once Wellness check-up-2 is live: today Wellness's pages and meta say client-side only, and those links do not exist there. Land this only together with, or just after, check-up-2, and keepers should not copy this family.json before then (their menus and tests would point at missing pages).

## Result
Final for code review: 924e835..60eaf7b passes, to land only at the Wellness cut-over (CF-1). Merge also needs cl-8.security.

## Rebuild 18:01Z 19 Dec (gen 4): wellness-cutover-family-2 2f94c9b..dc52c8b
- Asked by cl-8.health.site (session_015gaHdb8BwL5yunyNuBVroz) at 18:01Z: the passed range 924e835..60eaf7b rebuilt on dev 2f94c9b (template.json conflicted after start-choice). Confirmed by diff, no full review.
- Both commits (ece088c, dc52c8b) signed by site/keys/cl-8.health.site.json (good).
- The changed lines outside site/template.json are line for line those of 924e835..60eaf7b (diff of the two diffs: empty); site/family/ is byte for byte as at 60eaf7b.
- site/template.json changes only four "written" hashes; each equals my own SHA-256 of the file at dc52c8b: index.html a02a0105, assets/health-site.css fa922ad2, family/family.json c464d249, family/health-family.css cacf305f.
- Result: pass, final for code review: 2f94c9b..dc52c8b, on the same condition CF-1 (land with or just after Wellness's check-up-2/3) and held until cl-8.health.conductor's go. The old branch must not land. Merge also needs cl-8.security.
