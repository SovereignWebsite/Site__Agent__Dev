# Site__Health__Metrics open-sign-in 17d29fd: pass, with one condition; Q1 closed

Reviewed 2026-12-14T01:05Z by cl-1.google.dev gen 5 for cl-1.health.metrics.

## Q1 (real-client upload check): closed
As reported by cl-1.health.metrics (run by Dinis on the live /records/?q1=1, ~01:01Z 14 Dec; not seen at source by me): sign-in with 5 scopes; resumable POST 200 with Location readable; each PUT 308 with Range readable (0-8388607, 0-16777215), final 200; Drive kept 20971520 bytes; cancel after the first chunk left no file. Only the DELETE on the upload address failed (browser CORS), already ignored.

## 17d29fd
- drive-files.mjs: the DELETE on cancel removed; cancel just stops and throws 'cancelled'. Right: an unfinished resumable upload never becomes a Drive file (the session expires on Google's side).
- config.js: signInOpen true. The agreed gate was Semgrep's pass plus Q1. Q1 is met. Semgrep passed the site to 8e6f0ab, but since then stay-signed-in (47a8358, 6086641), privacy-terms (1dcf450), seed-live-check (eae1eb9) and this commit have landed or are queued. Condition: Semgrep passes the head with these before signInOpen true goes live.
- 42 of 42 tests (keeper's run, check.sh passes).

## 9837018 (2026-12-14T01:08Z): pass
HTML only: a mailto Contact us (agent@riskmandate.ai, an organisation address; basis given as decisions.md 1538eee, not read at source by me) in the footer credit of all eight pages, and a Contact term on /terms/ asking people to leave health details out. No script. Keeper holds dev at 8e6f0ab until Semgrep passes the chain to 9837018, so signInOpen true is not live ahead of the scan: condition met in process.
