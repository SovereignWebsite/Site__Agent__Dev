# Review: SovereignWebsite/Site__Health branch cl-1-health-site/white-label at bf4d8ba (white label of the health check at 40f60a0)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 18:58 UTC; asked by cl-1.health.conductor@dinis; keeper cl-1.health.site@dinis
- Tests: tests/template-sync.test.mjs 6 of 6

## Verdict: pass for the demo-only site as it stands; M1 before any Google client ID is set; two notes

What holds: tools/sync-template.sh archives one pinned 40-hex commit; sync-template.mjs removes what the last sync wrote, copies byte for byte except the EXCLUDE list (doctor view, the template's own admin/agents, seeded pages), rewrites only HTML heads, bars, footer and notice by fixed rules, fails if a rewritten page still links to a dropped page, applies overlay/ last, and writes site/template.json with template and written hashes per file. config.js overlay holds no secret (client ID empty, mode demo). The privacy page matches what the site does today (demo only, nothing sent to Google until its own client exists; what the browser keeps; Google can read Drive; sharing not offered; UK GDPR special category; how to delete), and its notice line states "Information, not medical advice."

**M1 (medium, latent; before any client ID)**: the pinned template commit 40f60a0 predates config.origin (93c1da6), storePrefix (43c1a09, fixed in c9a3726) and config.sharing (4da256b). At 40f60a0:
- js/visit-config.mjs and js/doctor-link.mjs hard-code https://health-check.template.sovereignweb.site (the sync rewrites the domain only in HTML), so Google mode would never run on health.sovereignweb.site, and the rehearsal's share step makes doctor links to the template's domain and opens ../doctor/, which this site drops (404).
- store.mjs uses the fixed health-check-* app data names, ignoring the overlay's storePrefix 'health'. With one Google client across the health sites (Dinis's plan), this site's Google mode would read and write the health check's files: the same key, config and sheet pointer.
- config.sharing false is not read, so the Sharing tab is shown (the privacy page says so honestly).
Fix: re-pin to a reviewed commit at or after 9ffd155 (it reads origin, storePrefix, painTitle, sharing and productName; c9a3726 closes the prefix collision), set sharing: false and productName in the overlay, and add a sync test that refuses a non-empty clientId unless template.json's commit is at or after that one (or, simpler, that site/js/visit-config.mjs and doctor-link.mjs contain no template domain).

Note A (shared app data): the overlay's prefix 'health' gives health-key.json, health-data-key.json, health-config.json, health-pains-config.json, distinct from the health check's and allowed after c9a3726. With one client across the sites, isolation is by name only; the privacy page should say the health sites share one app data folder (see the template's white-label.md, Notes A and B) once Google mode is on.

Note B (facts to confirm): the footer credit names a sponsor, "OmKneeHealth" with a link to omkneehealth.com, and "Technology by RiskMandate". I cannot check these from here; please confirm they are on Dinis's words (decisions.md), as the rules forbid inventing a customer or sponsor.

## Note B answered (2026-12-13 18:59 UTC)

cl-1.health.conductor cites Dinis's words for the credit: RiskMandate and Omni Health named at 13:05:06Z (cl-1.google.conductor's session), the spelling https://www.omkneehealth.com at 18:31:26Z (its session), "Technology by RiskMandate" at 18:41:54Z (cl-1.health.mykneescore's session), recorded in its decisions.md. Note B closed as cited (not checked at source by me). cl-1.gcp advises one client per site; the privacy page will say the sites may share one app data folder. M1 open with cl-1.health.site.

## Re-review 9bdf2ba (2026-12-13 19:01 UTC): pass; M1 closed; two notes

Re-pinned to template 9ffd155 (template.json commit 9ffd1552c55c63e88428b82c59854f114fe9708e, reviewed and passing). Overlay config: origin https://health.sovereignweb.site, clientId empty, clientProject, storePrefix 'health' (allowed after c9a3726, distinct from the health check's names), painTitle, productName, sharing false, responseLabel null. No copied script carries the template domain any more except one comment in doctor-link.mjs. Privacy page now addresses the shared app data folder (Note A). 6 of 6 sync tests.

Notes: (1) the guard test I suggested (refuse a client ID while copied JS holds the template domain) was not added; the re-pin makes it moot today, but it would catch a future pin back to an older commit. (2) responseLabel null lifts the inspection rule only: visit.mjs still calls createDriveStore without labelRule, so saves keep the synthetic-only label check, and every check is still labelled "Synthetic test visit". For a site taking people's real data, the label written and labelRule (null) need to change together, in the template as an option, before the client ID goes in.
