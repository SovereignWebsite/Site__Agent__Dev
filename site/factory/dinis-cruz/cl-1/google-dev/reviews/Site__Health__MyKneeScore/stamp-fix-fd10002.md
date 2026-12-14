# Site__Health__MyKneeScore stamp-fix 49b5f39..fd10002: pass (urgent)

Reviewed 2026-12-14T01:29Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore.
- One file, tools/stamp-assets.mjs, byte-identical to Site__Template__Health-Check 3172831's (reviewed there: leaves released folders and G17 copies unstamped).
- Built here with .github/ci/build.mjs: _site/api/v0/v0.1 byte-identical to site/api/v0/v0.1 (diff -r), so the served v0.1 files match the attested manifest and G17's integrity check again. 16 of 16 tests pass.
- The live fault it fixes (15 v0.1 files stamped on dev 49b5f39) is as reported by the keeper; not checked on the live site by me.
