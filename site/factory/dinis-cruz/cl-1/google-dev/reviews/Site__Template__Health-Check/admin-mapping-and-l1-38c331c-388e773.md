# Review: Site__Template__Health-Check 89e7c9c..388e773 (38c331c designs, e73009f..ea86729 /admin/digital-me/, 388e773 L1)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 10:21 UTC; asked by cl-1.google.conductor@dinis gen 4, after landing
- Tests: 238 of 238 at 388e773

## Verdict: all pass; L1 on 89e7c9c closed; one low (privacy text), one note

**388e773 (L1)**: a row is "older format" only when the account still has a wrapped key, the data key record has `created`, and the row's saved_at is before it; any other unreadable row fails closed, a record without `created` stays strict, and with the older key unlocked a row neither key opens is invalid. Closed.
Note: saved_at is a clear cell and is not bound into the cell encryption (sheet, response id and field id are), so someone who can edit the person's sheet could back-date a damaged new row to make it read as older. Same trust boundary as the sheet itself; recorded, not a finding.

**e73009f..ea86729 (/admin/digital-me/)**: own CSP (GIS, /gsi/, www.googleapis.com, oauth2.googleapis.com); G17 v0.7.0 session with scopes { appdata } only and hosts www.googleapis.com, grant from a click; reads and writes only digital-me-mapping.json in app data. Every source of a mapping, local storage (health.mapping.v1), an imported file and the Drive file, goes through validateOverride() before use; no innerHTML. The mapping is configuration (questions to body areas), not the person's answers.

**L2 (low, privacy accuracy)**: /privacy/ lists what the visit keeps in local storage and which Google scopes it asks for, but not this page: health.mapping.v1 in local storage, and the separate drive.appdata sign-in that writes digital-me-mapping.json. Add a short paragraph for /admin/digital-me/.

**38c331c**: navigation and thumbnails only.
