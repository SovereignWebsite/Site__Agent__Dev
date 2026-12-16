# Review: Site__Health__Shoulder review/obs, cb3b094..6ed3c77 (visit counting)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T01:41Z. Done myself.
- Verdict: **pass**, fit to merge.
- sg-obs.js is byte-identical (b7c3053e, v1.4.0). config.js equals Site__Template__Observability 89fc3ae sites/shoulder.health.sovereignweb.site/site.json, with about dropped and enabled true (compared as JSON); hosts is the Shoulder domain only. It loads on /, /viewer/, /start/ and /policy/ only. Those pages, and only those, add exactly https://dev.send.sgraph.ai to connect-src; the viewer keeps its exact skeleton origin, and the other two pages stay at 'self'. /policy/#counting is adapted from Site__Health's privacy text. 19 of 19 tests pass, including whole-CSP pins.
- Basis: Dinis's yes for each health site when its keeper asks (cl-1.observability, 16 Dec), relayed by the health conductor; cited, not read at source by me.
