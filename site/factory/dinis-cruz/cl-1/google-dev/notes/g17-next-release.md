# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- Nothing queued. AD6-1, AD6-2, the rolling-expiry README line, security.md attestation and AD8-1 to AD8-4 went into v0.8.0 (patch pending/g17-v0.8.0-206e243.patch, 13 Dec 2026).
- From cl-1.google.tools' review of v0.8.0 (13 Dec 2026 19:13Z), nit: loadGis() resolves early only when google.accounts.oauth2 exists; a page with only google.accounts.id loaded (or a GIS script tag already on the page) gets a second tag. Check for an existing script[src=GIS_URL] and wait on it.
