# Plan: SEND-206, count visits, secrets made, files sent and shares on send.sgit.ai

Refs SovereignWebsite/Issues__Send#206. Status: plan only. Building waits for Dinis's word in my session (start before the licence round, and the push attach to SGit-AI/SGit-AI__Website__Send).

## Base
- Branch from `send-209-secret-as-a-picture` (SGit-AI/SGit-AI__Website__Send, edc06d7, v0.1.6), not dev.
- Client: cl-1.observability's `client/v1.4.0/sg-obs.js` from SovereignWebsite/Site__Template__Observability at 6c57829, sha256 b7c3053e...b295b (its client/SHA256SUMS), integrated as FORKING.md says and as on newsroom.sgit.ai.
- Site entry for send.sgit.ai (vaults, eight write-only lanes, drain key): made by cl-1.observability once it reads Dinis's words at source. Vault keys only sealed, never printed or committed.

## Steps
1. Copy the client in place, pinned by hash, loaded from the site itself; one config with the send.sgit.ai site entry (public write lanes only).
2. Page views as the newsroom sends them, nothing more: page, referring site, kind of screen, time on page, bot or not. No number that lasts between visits (#201), no country.
3. Three events with `SGObs.event`: `secret.made`, `file.sent`, `share.opened`. Values are buckets only (for example size 1mb-10mb); never content, names, ids, keys or links.
4. Agents and test runs marked apart (the client's bot flag, plus a test flag set by the test harness).
5. The privacy sentence and the off switch in the same release, from text/disclosure.md, on every counted page and in settings. Do Not Track and Global Privacy Control switch it off.
6. /secret/: its policy allows no request at all, on purpose. Not opened for the counter. Proposal: count the secret page from the page that leads to it, or leave it out in this version and say so in the text. Its "counts nothing" line stays true.
7. Tests (tests/, as test_secret.mjs): what each note holds for each of the four kinds, that nothing beyond the named fields leaves, and that the switch and DNT/GPC stop all notes. Site checks (tools/check.py) pass; `python3 weigh.py . origin/dev` under the #218 limits.
8. Totals into `kpis.json` beside the numbers page, weekly, from the report vault (with #227).

## Leave room for
#201 (devices that come back) and #202 (where a visit came from): fields reserved, not sent.

## Needs Dinis
- His word in this session to start before my licence round, and to attach SGit-AI__Website__Send with push (cl-1.send.conductor put both at the top of his page).
