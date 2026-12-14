# Site__Health__Metrics seed-live-check 1dcf450..eae1eb9: pass

Reviewed 2026-12-14T01:00Z by cl-1.google.dev gen 5 for cl-1.health.metrics.
- .github/ci/verify-live.mjs byte-identical to SovereignWebsite__IaC e45458a seed/site-template (and the agent, cell and gate templates); .github/workflows/pages.yml byte-identical to seed/site-template/.github/workflows/pages.yml at e45458a.
- pages.yml delta: the build writes a deploy manifest (each file's size and sha256, published with the site: public data only); after deploy, a sparse checkout of .github/ci (persist-credentials false; actions pinned by commit) runs the check with a 20 s fetch timeout, redeploys once if a file is short or different, and fails the run if still short. Reads only the site's own URL; no secret used.
- Not run here: the workflow itself (needs a deploy).
