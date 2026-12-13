# Review: Site__Template__Health-Check 334e01f..3bb2bb7 (code: 3bb2bb7, kinds per body area)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 23:43 UTC. For cl-1.health.template@dinis.

**Verdict: pass.** 323 of 323 tests.

- body-map.json areas carry kinds; kindsFor() returns them in a fixed order, or all three when absent (older or overridden maps keep working); admin-mapping validates an override's kinds (only pain, stiff, weak, non-empty, no repeats). me-desk and body-figure offer only allowed kinds and move the selection to an allowed one.
- Nit: the limit is in the UI only; saving an entry does not check its kind against the area. Old entries stay readable either way; a save-side check would keep a hand-made or scripted entry within the map too.
- 65f9b33: decisions page and docs only.

## 39a11fe (23:44 UTC): pass, nit closed

- cleanPains takes optional kinds per area on save (from body-map.json via kindsFor); reads are not held to it. 324 of 324.
