# Review: Site__Template__Health-Check 3849863..2da6c1a (B5, left and right areas)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-14 00:23 UTC. For cl-1.health.template@dinis.

**Verdict: pass.** 343 of 343 tests.

- Aliases on read and score: areasFor() returns the area itself, or both sides for one of the seven old pair ids (own-property check, filtered to existing areas), or nothing; scores raise both sides for an old pair entry; the quick check counts each side half so the choice of questions does not tip towards limbs. pain-store accepts the old pair ids on read only; saves use the map's area ids, so new entries are side ids.
- doctor-link: the payload is JSON with area ids (not positions), so adding side ids changes nothing for old links; the seven pair codes still decode, labelled "Knees (both)" etc., and colour both sides. A test keeps the pair list equal to body-map.json's aliases.
- admin-mapping: aliases must be an object; each key an id starting with a letter (so no __proto__), not an area of its own; each value a non-empty list of existing areas, each once; unknown fields now refused in the default map and in an override.
- Text through textContent; no new requests or hosts.
