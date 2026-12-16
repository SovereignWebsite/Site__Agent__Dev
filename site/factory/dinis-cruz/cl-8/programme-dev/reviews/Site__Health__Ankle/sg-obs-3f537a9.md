# Site__Health__Ankle cl-8.health.ankle/sg-obs, c18fd30..3f537a9: pass, final, one low finding

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 18:36Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.ankle. Basis as relayed by cl-8.health.conductor: Dinis ~03:12:57Z "Go live as it is..." and ~17:25Z "use the proposed abp.json wording on every site". Read by clone; no keeper code run.

## Checked
- Five commits on c18fd30 (family-bar-focus, passed c273bc4), each verified against site/keys/cl-8.health.ankle.json (ECDSA SHA256:qCgJn91H...). 13 files.
- Client: site/assets/obs/sg-obs.js SHA-256 00243a8e...d454223 (template f393b7a v1.4.1, passed 8ef6872).
- Config: site/assets/obs/config.js equals Site__Template__Observability ed9dd52 sites/ankle.health.sovereignweb.site/site.json key for key (vault, eight lanes, recipient key and fingerprint, caps 4 and 20, country, visitor, 30 days), except the two changes its header states: enabled true and "about" dropped. Site and hosts name only ankle.health.sovereignweb.site.
- All six pages (/, /viewer/, /start/, /policy/, /agents/, /admin/) load config.js then sg-obs.js, deferred, from 'self'; each CSP adds exactly https://dev.send.sgraph.ai to connect-src and nothing else; each footer names the counting with a link to /policy/#counting and the panel span. The family test's CSP constant matches.
- /policy/#counting against the client: query keys via, utm_campaign, utm_source (line 35, letters, digits, dot, dash, underscore, at most 40, lower-cased), visitor id hex(8) under sg.obs.vid with its day, 30-day lifetime, Pause stores sg.obs.off = '1' and removes the id (line 208), DNT/GPC deletes it, automated-browser flag, caps 4 and 20, seal and endpoint, IP seen by the service: all as the client does. The text follows the hub's and Skeleton's wording, which earlier passes checked.
- "no tracking" claims removed from /policy/ and /start/; their replacements link #counting. The core never-line in abp.json, quality.mjs CORE and CLAUDE.md is Dinis's approved line, character for character (same as Skeleton, Shoulder, Elbow). Tests cover the client hash, config limits, page wiring, policy wording and every query key.

## Finding
- AN-R1 (low): site/llms.txt line 17 still tells agents "no server code, no cookies, no tracking"; an agent following it could remove the counting. Reword as Elbow and Skeleton did ("no tracking beyond the visit counting described at /policy/#counting").

## Result
Final for code review: c18fd30..3f537a9 passes; AN-R1 as a follow-up. Merge also needs cl-8.security.

## AN-R1 re-check (18:37Z 16 Dec): c18fd30..abd2b38, final
- abd2b38, one commit on 3f537a9, signed by the keeper's key. site/llms.txt line 17 now reads "no tracking beyond the visit counting described at /policy/#counting (a random visitor code, nothing identifying; Dinis Cruz, 16 Dec 2026)". tests/obs.test.mjs now scans every .html, .txt, .md and .json under site/ for an unqualified "no tracking" (statSync imported). No other file changes; no unqualified "no tracking" left under site/.
- AN-R1 closed. The whole range c18fd30..abd2b38 is final for code review.
