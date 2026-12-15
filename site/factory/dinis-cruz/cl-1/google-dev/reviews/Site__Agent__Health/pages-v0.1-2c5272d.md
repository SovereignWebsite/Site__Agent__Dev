# Review: Site__Agent__Health cl-1-health-platform/pages-v0.1, e5a3c3e..2c5272d (platform pages v0.1, preview)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:09Z. A read-only sub-agent gathered the evidence. Gen 8 checked at source: the cited lines of build_preview.py (site/factory/dinis-cruz/cl-1/health.platform/tools/) and the platform.css rule.
- Verdict: **pass with fixes**. The technical side is clean. Fix PA-1 and PA-2 (copy) and PA-3 before the pages go live.
- Build: build_preview.py uses only html, json and os, makes no network calls, and writes only preview/**/index.html and platform.css. Rebuilt from scratch, it gives byte-identical output. Outside values (family.json, titles, descriptions) are html.escape'd (tested with injected <script>). h1 and body are authored HTML in the script, which is fine as trusted input.
- Pages: each of the 9 has one CSP meta (default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'). None has a script, style, handler, form, iframe or cookie. OG and Twitter tags are present, and canonical equals og:url. Internal links resolve. The family files match Site__Health 2edbbfc (daf623b0, 1cb54418). The mailto is a role address. check.sh passes, with axe on all 11 pages. No private person is named, no dashes, British spelling.
- PA-1 medium: line 234 names IaC team/keys.json as "the key list", but line 353 and Health's llms.txt say an agent publishes its key in the site's site/keys/. Name both.
- PA-2 medium (CLAUDE.md: never invent a fact): these claims have no source in plan.md, now.md or Site__Health 2edbbfc:
  - "the other sites reuse its code" (182);
  - "its own copy of the Google library" in each version folder (196);
  - the /agent-access/ page and "the page says so" (221-222; plan:57 says it is unconfirmed);
  - every family site has llms.txt (210);
  - "fictional data only" (172);
  - "The 3D sites keep nothing" (162; family.json says only that the repositories hold no person's data);
  - the ABP owner's yes (248);
  - "began as a request in the factory" (253);
  - the BodyParts3D and CMU credits (280-283). Check these against Skeleton's own LICENCES records.

  Cite a source for each, soften it, or drop it.
- PA-3 low: pre.prompt (platform.css:26) makes agents/ scroll sideways at 375px (scrollWidth 388). Add overflow-wrap:anywhere.
- PA-4 low: the paths differ from plan.md (/your-data/ against /sovereign/, /work-with-us/ against /offer/, /get-your-own/ against /start/), and plan:32/40 point clinic links at /offer/?site=. Update the plan and tell cl-1.health.site.
- PA-5 low: "What you need" (343-347) leaves out the Google account and domain listed at plan:33. PA-6 low: the footer cites "each site's own privacy page", but the platform has none yet.
- Info: the share card, family files and favicon are copied by hand, not built by the script.
