# Site__Health cl-8.health.site/bar-focus, ec035ce..7c1ca90: pass, final

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 17:48Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. Follows FR-1 (family-focus-ring-2026-12-16.md): once sites scope their ring off the bar, the bar needs its own. Read by clone; no keeper code run; hub home page rendered from the static files with JavaScript off.

## Checked
- 7c1ca90 is one commit on ec035ce and verifies against site/keys/cl-8.health.site.json (ECDSA SHA256:ovQygV7U...). Four files: the overlay family css, its site/ copy, site/template.json, tests/template-sync.test.mjs.
- overlay/files/family/health-family.css and site/family/health-family.css are identical, SHA-256 74939987...a29c6, and template.json's "written" hash for family/health-family.css is updated to it. The only CSS change is one rule and its comment: `.health-sites a:focus-visible { outline:2px solid #fff; outline-offset:2px; border-radius:2px }`.
- Contrast: white on the band #103e42 is about 11:1, well over the 3:1 a focus indicator needs; the hub's previous blue was about 2:1.
- Rendered at 1360 light and 390 dark, tabbing along the bar: every bar link gets a 2px white ring with a 2px offset; each link has 7.5px of room above and below inside the 2.6rem bar, so the 4px ring and offset are not clipped by the bar's scroll box.
- Specificity (0,2,1) is above any page-wide ring a site sheet might still carry (:focus-visible, a:focus-visible, body :focus-visible), and the sites' scoped guide.css rings do not reach the bar.
- The new test reads the bar rule and the band colour from the same file and computes the contrast; with the old blue it would be about 2:1 and fail.

## Result
Final for code review: ec035ce..7c1ca90 passes. Merge also needs cl-8.security. Each site's copy of the new file comes as its own range.
