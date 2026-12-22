# Plan: SEND-206, count visits, secrets made, files sent and shares on send.sgit.ai

Refs SovereignWebsite/Issues__Send#206. Status: plan only. Building waits for Dinis's word in my session (start before the licence round, and the push attach to SGit-AI/SGit-AI__Website__Send).

## Base
- Branch from `send-209-secret-as-a-picture` (SGit-AI/SGit-AI__Website__Send, edc06d7, v0.1.6), not dev.
- Client: cl-1.observability's `client/v1.4.0/sg-obs.js` from SovereignWebsite/Site__Template__Observability at 6c57829, sha256 b7c3053e...b295b (its client/SHA256SUMS), integrated as FORKING.md says and as on newsroom.sgit.ai.
- Site entry for send.sgit.ai (vaults, eight write-only lanes, drain key): made by cl-1.observability once it reads Dinis's words at source. Vault keys only sealed, never printed or committed.

## Steps
1. Copy the client in place, pinned by hash, loaded from the site itself; one config with the send.sgit.ai site entry (public write lanes only).
2. Page views as the newsroom sends them, nothing more: page, referring site, kind of screen, time on page, bot or not. No number that lasts between visits (#201), no country.
3. Events with `SGObs.event`: `secret.made` and `secret.opened` (from /secret/done/, step 6), `file.sent`, `share.opened`. Values are buckets only (for example size 1mb-10mb); never content, names, ids, keys or links.
4. Agents and test runs marked apart (the client's bot flag, plus a test flag set by the test harness).
5. The privacy sentence and the off switch in the same release, from text/disclosure.md, on every counted page and in settings. Do Not Track and Global Privacy Control switch it off.
6. /secret/: its policy allows no request at all, on purpose, and stays closed. Choice (after cl-1.send.conductor's suggestion, 22 Dec 18:48Z): a small page of its own, /secret/done/, with the normal policy. When the person has finished (picture taken away, or secret opened), the last button on /secret/ sets one same-origin sessionStorage flag (`made` or `opened`, nothing else) and leads to /secret/done/. That page says what to do next, reads the flag, clears it at once, and sends one event (`secret.made` or `secret.opened`) only if the flag was there. The address carries nothing, not even which of the two.
   - Why a flag, not `?made` in the address: the address lands in history, logs and the counter's own page note; a reload or a direct visit would count again; a bot following links would count. With the flag, a reload, a bookmark or a direct visit counts nothing.
   - What could go wrong, and the answer: (a) the secret's own address (with its key in the fragment) must never reach the done page: the move is a plain link to a fixed path, /secret/ keeps `referrer: no-referrer`, and a test checks that the done page's note has no referrer and no fragment; (b) timing: a made and an opened close together could hint that two people shared, so events carry the day only, never the minute; (c) undercount: people who close the tab first are not counted, and the numbers page says so; (d) the flag is never a lasting number: sessionStorage ends with the tab, and the test checks it is gone after the event; (e) the switch, Do Not Track and Global Privacy Control stop the event on the done page as everywhere else.
   - Text: /secret/ keeps "this page counts nothing"; /secret/done/ says what it counts, beside the switch.
7. Tests (tests/, as test_secret.mjs): what each note holds for each of the four kinds, that nothing beyond the named fields leaves, and that the switch and DNT/GPC stop all notes. Site checks (tools/check.py) pass; `python3 weigh.py . origin/dev` under the #218 limits.
8. Totals into `kpis.json` beside the numbers page, weekly, from the report vault (with #227).

## Leave room for
#201 (devices that come back) and #202 (where a visit came from): fields reserved, not sent.

## Needs Dinis
- His word in this session to start before my licence round, and to attach SGit-AI__Website__Send with push (cl-1.send.conductor put both at the top of his page).
