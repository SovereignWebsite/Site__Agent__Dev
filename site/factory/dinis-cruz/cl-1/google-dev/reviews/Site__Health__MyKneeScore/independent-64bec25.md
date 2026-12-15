# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/independent, 33ec3f4..64bec25 (independent again, 41 files)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T21:17Z. Done myself, with a script over every HTML page outside api/ and vendor/. The basis (Dinis ~21:07Z via the conductor, plan agreed 21:09Z) is cited, not read at source by me.
- Verdict: **pass**, fit to merge. IND-1 and IND-2 are wording, and can follow.

## The three things asked
- The medical-advice line: all 40 pages contain "not medical advice". None is missing.
- Links that point nowhere: every internal href resolves to a file or a folder with index.html, except /changes.json on admin/changes/. The build writes that file (.github/ci/build.mjs), so it is fine on the live site.
- No public page links to /admin/ except privacy.html, which links to Requests to Google, as the article says.
- Remnants: no page has health-sites, data-health-family, family-bar, family-credit or "Health family" outside the change articles. "Sovereign Website" stays only in admin/index.html (the site's origin story) and the new article. The privacy page names the health check template only as the source of the sign-in and Drive code, as the article says.
- 59 of 59 tests pass.

## The article (admin/changes/2026-12-15-evening.html), checked
- The removed bar's links match what the home page had at 33ec3f4: Health, My Knee Score, Health metrics, Supplements.
- The removed credit lines, the Sovereign Website menu and links, the privacy and terms rewording, admin reachable by address only, and the version strip and contact address kept pending Dinis: all match the diff.
- "Reviewed by cl-1.google.dev and scanned by cl-1.security.semgrep before merging. Their records will be cited here when they pass." This is stated as a plan, which is fine. Cite this record once it merges.

## Findings
- IND-1 low (wording): the article's Open section says "The anonymous visitor id for counting waits on his decision". A lasting visitor id is pseudonymous, not anonymous (HS-OBS-2, fixed in sg-obs v1.3.1's own wording). Say "a visitor id for counting".
- IND-2 info: css/family.css still carries the .family-bar rules, now unused, alongside the new .sg-obs-panel-btn link style. Remove the dead rules, or rename the file, since nothing on the site is a family any more.
- 2026-12-15T21:19Z: 64bec25..ec80d83: **pass**. IND-1 is fixed with a one-line article change ("A lasting visitor id for counting (pseudonymous, not anonymous)"). IND-2 is accepted as open: the unused .family-bar rules are kept in case the bar comes back. The branch is fit to merge.

## restore-credits: 9a92af2..f1bae93, read against v0.1.31 (9a92af2^1) (2026-12-15T22:18Z)
- Verdict: **pass**, with RC-1 (low) to fix. The basis is Dinis, quoted in the night article ("The only thing you want to remove from MKS is the top nav bar ... since we will move it to the MyKneeScore.com domain", ~22:09Z in the conductor's session). It is cited, not read at source by me.
- Against v0.1.31, the only changes outside the articles are:
  - the family bar removed (no family-bar, data-health-family or "health family" text on any page);
  - the privacy "Family" bullet reworded to "Who is behind it", and "as part of the health family" dropped from privacy and terms;
  - the template line no longer mentions "family sites";
  - family.css keeps the sg-obs button style and adds .sws-top ~ .family-credit { --family-top: 2.6rem }.
- All 41 pages keep "not medical advice". Every internal link resolves, except the build-written /changes.json. 59 of 59 tests pass.
- RC-1 low: the night article says the credit line "Technology by RiskMandate · Sponsor: OmKneeHealth" and "Based on the health check template" are put back "on every page". 40 of 41 pages have them, but admin/changes/index.html (the change-control hub) does not, although it had the credit line in v0.1.31. Either restore it there or reword the article.
- 2026-12-15T22:24Z: f1bae93..211e0ab: **pass**, RC-1 fixed. The change-control hub has the v0.1.31 footer back (the credit line and the template line) and the menu, without the family bar. restore-credits is fit to merge.
