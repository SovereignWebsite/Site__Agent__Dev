# Review: Site__Template__Health-Check 952e0ed (agentAccessDemo, API v0.6)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T10:42Z, done myself.
- Verdict: **changes needed** (HC69-1, small).
- Tests: 604 of 604 pass; `api-release check` ok; v0.5 untouched. visit.mjs `agentsOn = agentAccess === true || (!live && agentAccessDemo === true)` is right, and site-config checks the new key as a boolean.

## Finding
- HC69-1 low, site/api/v0/v0.6/config.js (and latest/): the API's shared defaults set `agentAccessDemo: true`. configure() merges these defaults under every site's overrides (site-config.mjs:63, `{ ...defaults, ...overrides }`), so a family site that pins v0.6 and does not name the key (Site__Health, Health metrics, MyKneeScore and Supplements today) shows the agent access demo again in its rehearsal. That is the opposite of the "default false" intent and of the conductor's rule. tests/agent-access-off.test.mjs pins it (`config.agentAccessDemo === true`). Fix: default false in the versioned config.js. The template's own site sets true where it configures itself, as the family sites do with their own config. Add a test that configure() with no overrides gives false.
