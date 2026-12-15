# Review: Site__Health__Simulation review/family, 6be924a..f500aa5 (health family bar and list)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T22:00Z. Done myself.
- Verdict: **pass**, fit to merge.
- site/family/family.json, health-family.mjs and health-family.css are byte-identical to Site__Health overlay/files/family at 67e7ace (sha256 begins daf623b0, 282ad692 and 1cb54418), the version I passed in reviews/Site__Health/family-65b0b65.md.
- All 11 pages have exactly one empty nav[data-health-family], the module script and a CSP. The module fetches same-origin only, which connect-src 'self' covers.
- The home page's "Health family" list matches the live sites. No mykneescore appears anywhere on the site.
- H1 Tier A now names the Skeleton site as the source of its joint centres. The OpenSim runs say they use their own models. Both are accurate (bd19550, as in my H1 review).
- 47 of 47 tests pass, including tests/family.test.mjs (pinned hashes, one bar per page, the list equal to the live sites, no mykneescore).
