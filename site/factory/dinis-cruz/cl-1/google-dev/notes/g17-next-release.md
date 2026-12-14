# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- Nothing queued. AD6-1, AD6-2, the rolling-expiry README line, security.md attestation and AD8-1 to AD8-4 went into v0.8.0 (patch pending/g17-v0.8.0-206e243.patch, 13 Dec 2026).
- DONE in v0.11.0 (pending/g17-v0.11.0-4e982ec.patch): from cl-1.google.tools' review of v0.8.0 (13 Dec 2026 19:13Z), nit: loadGis() resolves early only when google.accounts.oauth2 exists; a page with only google.accounts.id loaded (or a GIS script tag already on the page) gets a second tag. Check for an existing script[src=GIS_URL] and wait on it.

- From HC54-6 (Health-Check family bar, 14 Dec): a cheap, offline check of a kept sign-in (persist tab or device) without opening the seal or calling Google, e.g. a static keptSignIn({ clientId, storage }) returning { expires } from an unsealed expiry field, or removing an expired entry on page load; needs the expiry outside the seal (bound in the AAD) so it is not trusted for anything but a hint.

- RELEASED v0.11.0 (Appdata dev 9a022cd; conditional drop; resume({ signal }); a signed-in signOut still removes everything kept): (cl-1.google.dev gen 6, 14 Dec 12:50Z, from review HC72-1) resume() with persist 'device': a resume that the page has abandoned (time limit) and then fails runs dropTab(), which can remove a NEWER kept entry written by the person's later sign-in. Make dropTab() conditional on the stored entry still being the one this resume read (compare the sealed raw value), or offer resume({ signal }) so a page can abort it.
