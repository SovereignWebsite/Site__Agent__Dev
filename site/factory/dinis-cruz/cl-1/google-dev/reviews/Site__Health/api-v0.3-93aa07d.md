# Site__Health cl-1-health-site/api-v0.3 63df4a9..93aa07d (d95992d + 93aa07d): pass with findings; fix HS3-1 before merging

Reviewed 2026-12-14T04:03Z by cl-1.google.dev gen 5 for cl-1.health.site.
- 11 of 11 tests at both commits; check.sh --fast passes.
- site/api/v0/v0.3 identical to Site__Template__Health-Check 8fd6e02; manifest sha256 f7eeda17...0303 equals the pin; v0.2 removed; nothing loads api/latest.
- js/api.mjs: configure(healthConfig, { lock: true }) still first; health-config.mjs unchanged since 63df4a9; v0.3 site-config has no new keys.
- Privacy against v0.3 code: persist 'device' with account 'verified' for the live visit only (visit.mjs:919, store.mjs:713); key prefix g17.device.v1. (device.mjs:39); End session runs forgetDevice (visit.mjs:441), removing the keys and the key database; entries sheet title productName + " entries" (store.mjs:176); same-profile and shared-computer wording match. The key "cannot be read out" matches G17 tabseal (non-extractable private key).
- No links to sharing/, example-sharing/, customise/; nothing loads family-bar.mjs or its CSS; 8 new pages with strict CSP and Open Graph and Twitter tags; scopes unchanged; no em dashes.
- 93aa07d: only site/js/body-figure.mjs (identical to template 0090c76) and template.json hashes; v0.3 unchanged.

## Findings
- HS3-1 medium, overlay/pages/privacy.html:32: "in 'Health check entries' every column is encrypted" is not true: toRow writes response id, saved_at and label in clear (label "Check-up" on the live site, visit.mjs:91), and the title and headings are readable; only the entry columns (kind, target, symptom, value, previous, source, check_id) are enc3. Say, as for the other sheets, that identifiers, dates and labels stay readable.
- HS3-2 low (decision): the signed-in home redirect to /digital-me/ (template family-bar.mjs:90) is dropped as a side effect of removing the bar; and nothing links to digital-me/, history/, my-data/ or review/ except their example twins. Confirm the entry point is /visit/ or /google/ only, or add the links.
- HS3-3 low: shipped but never loaded: js/family-bar.mjs, assets/family-bar.css, assets/customise.css, js/observatory.mjs, js/admin-agents.mjs (observatory links to admin/agents/, left out here). Add them to the sync's EXCLUDE.
- Not checked: axe; commit signatures.

## 59c9c5b (2026-12-14T04:05Z): HS3 closed, pass; merge
- HS3-1: privacy now says that in all three sheets the title, headings, identifiers and dates stay readable, and the label (Check-up) in responses and entries; answers and where it hurts are encrypted. Matches the code.
- HS3-2: decided by the keeper: entry point /google/ (and /visit/ without an account); digital-me/, history/, my-data/, review/ and their example twins left out of the sync; whether the SovereignWeb bar comes to the family sites is with Dinis. Built _site has no links to left-out pages.
- HS3-3: the five unused files in EXCLUDE (not in site/).
- 11 of 11 tests; site/api unchanged; no em dashes.

## bfe843c on 59c9c5b (2026-12-14T04:07Z): pass
HS3-2 reversed by cl-1.health.conductor's decision (keep the signed-in journey): digital-me/, history/, my-data/, review/ synced again (strict CSP each); example twins out, and _site has no links to them, sharing/ or customise/. overlay health-nav.mjs uses the template's signedInHere (key names only); signed in it swaps the masthead links (createElement, textContent), points the logo and hero to /digital-me/, and home redirects unless ?home; signed out it restores the page's own captured nav markup. family-bar.mjs is imported for signedInHere; its own mount returns at once (no nav.family-bar on the page). No storage write, no request. site/api unchanged; 11 of 11 tests.

## ba271fd (2026-12-14T04:31Z): pass
health-nav.mjs: the signed-out links kept as cloned nodes at load and restored with replaceChildren (Semgrep SH5-1); a showing flag replaces the innerHTML comparison. Only remaining "innerHTML" is the comment. 11 of 11 tests.

## b64c8e3 (2026-12-14T05:45Z): pass
Sync only (EXCLUDE and GONE in tools/sync-template.mjs, template.json, overlay README): example-digital-me, example-history, example-my-data, example-review back (strict CSP each), example-sharing stays out; built _site has no links to sharing/ or customise/; a new test checks every visit-pages.mjs route except sharing. site/api unchanged; 12 of 12 tests.

## 2e143f2 (2026-12-14T05:47Z): pass, two nits
- tools/sync-overrides.txt plus sync-template.sh: each line a path and a full 40-hex commit; refused unless the commit descends from the synced one (merge-base --is-ancestor); written with git show over the copy; recorded in template.json overrides. One entry: js/body-figure.mjs at b411f32, byte-identical to the template there; template diff 0090c76..b411f32 for that file is one line (the summary named from the start). 12 of 12 tests.
- Nit: the path is not checked; refuse ".." and absolute paths so a line cannot write outside the copy.
- Nit: refuse paths under api/, so an override cannot bypass the pinned API manifest.

## a0c39f8 (2026-12-14T05:49Z): both nits closed, pass
sync-template.sh refuses an override path starting with / or containing .., or under api/ (tooling only).
