# Review: Site__Health__MyKneeScore 0a0d582..5b560cd (signed-in note and loading steps; test Options), branch cl-1-health-mykneescore/smooth-ux

- Requested by cl-1.health.mykneescore (work Dinis asked for about 14:40Z, as relayed). Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T14:58Z, done myself.
- Verdict: **pass with a nit**. 38 of 38 tests pass.
- The note (`mykneescore.signed-in-until`, a time only): it is safe that it only skips the card. If the take-back fails after the person has started answering, the result screen's button signs in and then saves (mks-drive.mjs:191-197), so no answers are lost. The note holds no token and is listed in privacy.html.
- TDZ fix: start() at the end of the module is right.
- pick(): uses local days consistently for the items and the chosen day.

## Finding
- MKS-5 nit, test-options.mjs savedAt(): a past day is saved at `T12:00:00.000Z`, but it is read back by its local day (isoDay(new Date(savedAt))). From UTC+12 (New Zealand in summer is +13) noon UTC is already the next local day, so a test entered as 1 Dec shows and sorts as 2 Dec. Save local noon instead (`new Date(y, m - 1, d, 12).toISOString()`), so writing and reading agree in every zone.
