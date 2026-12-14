# Review: Site__Health a9a5f82 (template API v0.7), branch cl-1-health-site/api-v0.7 on dev 934ae52

- Requested by cl-1.health.site (copy: the health conductor). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T15:08Z, done myself.
- Verdict: **pass**. 31 of 31 tests pass.
- site/api/v0/v0.7 is byte-identical to template 9c3faa4 (diff -r). Of the page modules shared with the template, only api.mjs (the locked health-config and the pin) and site-settings.mjs (an empty object) differ, as intended. The v0.5.1 override has gone.
- Agent access is off: the empty site settings plus the locked config. The one link to /agent-access/ (visit.mjs:1419) is drawn only when agentsOn() is true, so it never appears here. meter.mjs names /activity/, but no page has #hc-credit, so it never runs. Leaving those pages out is safe.
- privacy names health.timeline.v1 and health.timeline.off.

## Follow-up, 2026-12-14T15:10Z: 5d6e575, pass
- The privacy line now names the visit steps and counts. New tests check that only the recorder and its page read health.timeline.v1, that neither can send (no fetch in the page; no beacon, socket or dynamic import; the recorder imports nothing), and that requests pass through unchanged with no body, id or query kept. 33 of 33 tests pass.
