# Review: Site__Health__Platform cl-1-health-platform/sg-obs, 036464f..ab67a81 (visit counting)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T01:42Z. Done myself.
- Verdict: **pass**, fit to merge after Semgrep.
- sg-obs.js is byte-identical (b7c3053e). config.js equals Site__Template__Observability ed9dd52 sites/platform.health.sovereignweb.site/site.json, with about dropped and enabled true, except about_url and privacy_url, which point to this site's /privacy/ rather than /policy/; that difference is declared and right for this site. hosts is the platform domain only. Every page loads both scripts. The CSP gains script-src 'self' and connect-src https://dev.send.sgraph.ai only. The rebuild is byte-identical, no page still claims to have no script or no counting, and 4 of 4 tests pass (they pin sg-obs.js and allow exactly the two scripts, with no inline script).
- Basis: Dinis's approval for every health site, via the conductor (~01:37Z); cited.
