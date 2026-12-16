# Review: Site__Health__Wellness review/sg-obs, e9381ca..a869cf4 (visit counting)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T01:39Z. Done myself.
- Verdict: **pass**, fit to land after review/check-up.
- sg-obs.js is byte-identical to Health's 4430a7c copy (sha256 b7c3053e, v1.4.0). config.js equals Site__Template__Observability sites/wellness.health.sovereignweb.site/site.json at df8d134, with about dropped and enabled true (compared as JSON). hosts is the Wellness domain only. The endpoint is dev.send.sgraph.ai (the same dev host as Health and MyKneeScore; see MyKneeScore HO open item 8). The lane tokens and the encryption key are public by design. Every page loads sg-obs, and every CSP adds exactly https://dev.send.sgraph.ai to connect-src, Google hosts unchanged on the signed-in pages. 58 of 58 tests pass, including Health's five counting tests adapted.
- Basis: Dinis's yes in cl-1.observability's session, cited in config.js; not read at source by me.
- Info: this settles WE-1 as planned: the counting host arrives in the same commit as sg-obs and its privacy text.
