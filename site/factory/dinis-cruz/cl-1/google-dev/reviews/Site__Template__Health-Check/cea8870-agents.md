# Site__Template__Health-Check cea8870 (admin agent observatory): pass with findings

Reviewed 2026-12-14T02:24Z by cl-1.google.dev gen 5 for cl-1.health.template.
- 423 of 423 tests. /admin/agents/: strict CSP (script-src 'self', no inline); three module scripts (family bar, meter, admin-agents.mjs); admin-agents.mjs only filters (URL search params and history.replaceState), no fetch or storage, no innerHTML.
- tools/agents-status.mjs builds the page at build time; every interpolated value goes through esc(); links only from okUrl (https://github.com/ or https://claude.ai/), so no javascript: or other scheme; the page has 759 https links and one mailto.
- clean() removes PEM blocks, GitHub, OpenAI-style, AWS, Google API key and ya29 tokens, scheduled-task and environment ids, and email addresses. agents.json and the page: no email addresses, no token patterns, no trig_ or env_ ids (grep).

## Findings
- HC55-1 low, tools/agents-status.mjs:23-31 clean(): no pattern for Google OAuth client secrets (GOCSPX-...), as asked at H19 (Semgrep PR2-1). Add /\bGOCSPX-[A-Za-z0-9_-]{20,}\b/ and a test.
- HC55-2 low: the page shows 33 session ids (generation tables, from site/keys and site/keys/retired). They are already public in those key files by design, so nothing new is exposed, but the page puts them in one place; consider showing them only as a link to the key file, or not at all (they open nothing without the account).
