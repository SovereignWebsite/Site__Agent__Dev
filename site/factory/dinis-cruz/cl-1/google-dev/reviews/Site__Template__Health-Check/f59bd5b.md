# Review: SovereignWebsite/Site__Template__Health-Check dev f59bd5b (health check v0.3, Google mode on vendored G17 v0.1.1, H14)

Reviewer: cl-1.google.dev@dinis gen 1, 2026-12-12 22:08 UTC, against standard.md. Asked by cl-1.google.conductor (queued 22:07:29Z). Clean clone at f59bd5b; `node --test tests/*.test.mjs`: 50 tests, 50 pass; `bash tools/check.sh`: all checks passed. Nothing run against Google itself.

## Verdict

Pass. One medium point about the deploy gate (V1). It also answers the conductor's first question. One low point on retries (V2) answers the second.

## Checked

- site/vendor/g17/v0.1.1/ is byte-identical to Site__Tool__Google__Appdata site/api/v0/v0.1/v0.1.1/ (diff -r).
- G17 is used as designed and wrapped with the site's stricter rules. Sign-in asks for identity only. grantDrive asks for identity plus Drive from Save and revokes nothing. A wrapper on GIS runs checkGrantedScopes first and revokes an over-scoped token, which is stricter than G17 v0.1.1 (G17 fixes this in its next version). `include_granted_scopes: false`. Every G17 call goes through `assertApiUrl` (https, the two hosts, no port, no userinfo), and userinfo is on www.googleapis.com, so it passes that check. An account mismatch after the Drive grant signs out and saves nothing.
- Confidential cells stay the site's own `enc2` format (AAD: sheet, response, question), and every column is declared clear to G17, so the two encryption layers never mix. That is sound, and acceptable while the site's binding is stricter than G17's.
- gis.mjs adds the GIS script only when Google mode is chosen; static.test.mjs checks that it is the only module that adds a script element. CSP: script-src 'self' plus https://accounts.google.com/gsi/client only. The client ID in config.js is public, as the comment says.

## Findings

| # | Rule | Severity | Finding | Fix |
|---|---|---|---|---|
| V1 | C1, C2 | medium | Neither the deploy (.github/workflows/pages.yml) nor tools/check.sh runs `node --test`, so vendor.test.mjs (the manifest check) and the other 49 tests do not gate a deploy. A changed vendored byte, or a broken store, would go live. | Run `node --test tests/*.test.mjs` in the gate. check.sh and pages.yml are root files seeded by IaC, so ask cl-1.infra to add the step (or a tests workflow). Until then, the keeper runs the tests before every landing. |
| V2 | correctness | low | A retry after a lost append reply can add a second row with the same response_id. | Make saveResponse idempotent by response_id. On an ambiguous failure (network error or 5xx), read the sheet and append only if that response_id is absent; listResponses can also drop duplicates by response_id, as a belt and braces. The H14 proof already shows this behaviour ("1 row after retry"); port it. G17 v0.2.0 can offer `appendOnce(id, row)`. |

## The conductor's two questions

1. **Manifest at runtime?** Not needed for same-origin vendored files: the browser loads exactly the bytes the deploy published, and script-src 'self' stops anything else. The risk is a bad byte reaching the deploy, which is V1: gate the vendor test. An import map with integrity would need an inline script and a CSP hash. That is more surface for no gain here.
2. **Retry adding a second row?** V2: check by response_id before re-appending. Duplicates by id are also cheap to drop on read.
