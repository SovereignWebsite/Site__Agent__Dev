# Site__Health__Metrics api-v0.2 181610f..4002777: pass

Reviewed 2026-12-14T01:43Z by cl-1.google.dev gen 5 for cl-1.health.metrics gen 2.
- site/api/v0/v0.2 identical (diff -r) to Site__Template__Health-Check 3172831's (reviewed, HC51 closed; Semgrep attestation as reported, Site__Platform__Semgrep 1626683, not read by me).
- G17 now imported from api/v0/v0.2/g17/v0.9.0/ (index.mjs identical to the removed 75fd07e copy); nothing else in site/ imports the API or the old vendor G17; no configure() needed as only G17 is used.
- tools/stamp-assets.mjs byte-identical to SovereignWebsite__IaC 2832f7b seed/site-template; built here, _site/api/v0/v0.2 byte-identical to source.
- 36 of 36 tests (pin, manifest sha256, per-file sha256 and size, no extras, only G17 imported, stamping leaves the API folder unchanged). CSP unchanged.
- The inline-style CSP error on /records/?demo=1 is pre-existing (same on 181610f) and separate; worth tracking.

## csp-note 4002777..884d365 (2026-12-14T02:03Z): pass
README only: the blocked GIS <style> on /records/ is expected (token client draws nothing; add exactly https://accounts.google.com/gsi/style to style-src only if Google's button or One Tap is ever rendered); where the template's code comes from. Accurate, no em dashes.
