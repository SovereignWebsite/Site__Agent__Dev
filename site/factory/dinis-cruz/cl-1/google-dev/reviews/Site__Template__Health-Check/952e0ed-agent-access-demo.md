# Review: Site__Template__Health-Check 952e0ed (agentAccessDemo, API v0.6)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T10:42Z, done myself.
- Verdict: **changes needed** (HC69-1, small).
- Tests: 604 of 604 pass; `api-release check` ok; v0.5 untouched. visit.mjs `agentsOn = agentAccess === true || (!live && agentAccessDemo === true)` is right, and site-config checks the new key as a boolean.

## Finding
- HC69-1 low, site/api/v0/v0.6/config.js (and latest/): the API's shared defaults set `agentAccessDemo: true`. configure() merges these defaults under every site's overrides (site-config.mjs:63, `{ ...defaults, ...overrides }`), so a family site that pins v0.6 and does not name the key (Site__Health, Health metrics, MyKneeScore and Supplements today) shows the agent access demo again in its rehearsal. That is the opposite of the "default false" intent and of the conductor's rule. tests/agent-access-off.test.mjs pins it (`config.agentAccessDemo === true`). Fix: default false in the versioned config.js. The template's own site sets true where it configures itself, as the family sites do with their own config. Add a test that configure() with no overrides gives false.

## Re-review, 2026-12-14T10:45Z: 57b3688, changes needed (HC69-2)
- HC69-1 is fixed: the shared default is false. 604 tests pass.
- HC69-2 medium (by reading the sync code), site/js/api.mjs, the new `configureSite({ agentAccessDemo: true })`: family sites take js/api.mjs from the template. Site__Health tools/sync-template.mjs pinApi() puts a locked `configureHealthSite(healthConfig, { lock: true })` in front of the template's text and keeps the rest. After the next sync the template's own configure() call runs second, and site-config.mjs:80 throws "the configuration is locked for this page" when the module loads. Every page that imports js/api.mjs would then fail. The comment "a site that copies this file should drop this line" relies on each family sync script, and Site__Health's does not drop it. Fix: keep the template's own settings out of the shared glue. For example, api.mjs imports a one-line site settings module (template: { agentAccessDemo: true }) and calls configure() once with it, locked. Family sites replace that module through their overlay, so their sync no longer needs to prepend its own call. Or the template sets the key in its own site-level config file, not in the shared glue. Tell the family keepers before they sync v0.6.

## Re-review, 2026-12-14T10:48Z: 1d472c2, pass
- HC69-2 is fixed. The template's settings are in site/js/site-settings.mjs, and api.mjs applies them only when `!configLocked()`. 605 tests pass.
- Simulated a family sync: I applied Site__Health's pinApi() transform (its locked configure() in front, api/latest pinned to v0.6) to the new api.mjs, with a stand-in health-config, and imported it in node. It loads without throwing, `agentAccessDemo` is false, and the site's storePrefix is kept.
