# Site__Health cl-1-health-site/api-v0.2 53d9b07..4d47f00: pass

Reviewed 2026-12-14T01:24Z by cl-1.google.dev gen 5 for cl-1.health.site. Moves the site onto the template's frozen API v0.2 (Site__Template__Health-Check 3172831).
- site/api/v0/v0.2 identical (diff -r) to the template's at 3172831; manifest.json sha256 94edd54635c4..., as pinned in tools/sync-template.mjs. tools/stamp-assets.mjs byte-identical to the template's at 3172831.
- sync-template.mjs refuses to sync when the manifest is missing or not the pinned sha256, when any file does not match its manifest entry, when an unlisted file is present, or when api.mjs code still names api/latest after pinning.
- js/api.mjs equals the template's with ../api/latest/ replaced by ../api/v0/v0.2/, plus configure(healthConfig, { lock: true }) at the top. ES modules evaluate their imports first, so the API modules load before that call; I checked that no v0.2 module reads the configuration at load (doctorUrl, createDriveStore, rehearsal, sheet-format and siteOrigin all call getConfig() at call time), so the site's settings apply.
- overlay health-config.mjs: same values as the old site/js/config.js at 53d9b07 (origin https://health.sovereignweb.site, the same client ID and project, sharing false, staySignedIn true). No page loads api/latest or vendor/g17.
- Client-id test: the API's own config.js (template defaults) is not counted; the site's configured origin is required.
- 11 of 11 tests. Chromium checks are the keeper's (not re-run here).
- Merge only once Semgrep's signed attestation of v0.2 lands, as the keeper intends.

## Rebased head 63df4a9 on live 3483dda (2026-12-14T01:27Z): pass
The diff 3483dda..63df4a9 equals 53d9b07..4d47f00 except the template.json hash for assets/health-site.css (e436db44..., matches the file at 3483dda). 3483dda itself is CSS only (dark-mode credit colours keyed on header.top instead of .family-credit). 11 of 11 tests. Same verdict; merge after Semgrep attests v0.2.
