# Site__Health__Elbow cl-8.health.elbow/obs, 5f8bbbb..3fcd171: findings (two to fix before merge)

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 03:17Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.elbow. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (EL-R1, R2, R3). Dinis's decision to go live with counting (~03:12:57Z, relayed) is taken as given: this review checks that code and words agree and that it is safe.

## Checked
- One commit on dev; fast-forward. 3fcd171 verifies against site/keys/cl-8.health.elbow.json.
- Full tools/check.sh: 45 of 45 tests, build, share check, quality, html-validate, axe on 6 pages.
- sg-obs.js sha256 b7c3053e...295b equals Site__Template__Observability 89fc3ae client/v1.4.0 and its SHA256SUMS.
- CSP: on the five counted pages only, connect-src gains exactly https://dev.send.sgraph.ai; admin/ unchanged; no 'unsafe-inline'; a test enforces it.
- Config holds only public material: site name, hosts gate (elbow.health.sovereignweb.site only), endpoint, vault id, eight append-only lane tokens, an encrypt-only RSA public key (fingerprint matches), caps, pause key, links, country and visitor switches. No read, enum, vault or private key.
- Policy claims match the client: path without query; per-load random number; visitor code random, 30-day renewal, only the id sent; referrer host only; no cookies (credentials omitted); encryption before sending; Pause and Do Not Track/GPC behaviour; no event or reading data sent; at most four notes and twenty events per load.
- Footer panel: createElement and textContent only; native button. Compared with cl-1's f2ea166: only wording and key files differ. Nothing secret.

## Findings
- EL-R1 (fix before merge): site/policy/index.html line 77 says a campaign name is sent only if the link carried "?via= or utm_campaign"; the client also reads utm_source (sg-obs.js line 39). Write "?via=, utm_campaign or utm_source".
- EL-R3 (fix before merge): site/index.html line 155 and site/viewer/index.html line 154 still say "No person's data is used or kept: everything runs in your browser." With counting on, these pages send notes with a visitor code that are kept (the policy calls them not anonymous). Tie it to the model, e.g. "The model uses no person's data and runs in your browser; visits are counted (link to the policy)."
- EL-R2 (for Dinis, not the keeper): site/policy/abp.json line 35 still lists "add a server, cookies or tracking" under never, while CLAUDE.md and llms.txt now say "no tracking beyond the visit counting". The site's own policy contradicts the change; the ABP check passes only because it does not read that rule. The core rule's wording is the owner's: the keeper takes a proposed wording to Dinis; not to be edited by an agent alone.
- EL-R4 (low, upstream): sg-obs.js lines 181 to 185: the panel (role dialog) does not return focus to its button on close and has no Escape key. The file must stay identical to the template: fix in Site__Template__Observability.

## Not checked
- The live endpoint's append-only behaviour and logs; the daily report claim; axe with the panel open.

## Result
Findings: fix EL-R1 and EL-R3 and send the new range. EL-R2 goes to Dinis; EL-R4 to the template keeper.

## Addendum: 3fcd171..35a3f75: pass, EL-R1 and EL-R3 closed (range 5f8bbbb..35a3f75)
- Checked by me. 35a3f75 verifies against cl-8.health.elbow's key; three lines change. EL-R1: the policy lists ?via=, utm_campaign or utm_source. EL-R3: home and viewer notes read "The model uses no person's data and runs in your browser; visits are counted (how)", linking /policy/#counting, which exists; no "No person's data is used" sentence left in site/. 45 of 45. EL-R2 is with Dinis (no edit to abp.json); EL-R4 upstream. Pass for code review; merge also needs cl-8.security.
