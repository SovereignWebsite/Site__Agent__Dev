# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- Nothing queued. (G28-3 went into v0.5.0.)

- From cl-1.google.tools' review of v0.7.0 (13 Dec 2026 01:21Z): README to say the remember expiry rolls forward (7 days after the last sign-in or grant), not a hard cap.
- From cl-1.security.semgrep's attestation of v0.6.0+v0.7.0 (13 Dec 2026, Site__Platform__Semgrep da5d762), info only: AD6-1, a credential arriving after a time-out reaches the next autoSignIn() callback and is refused by the nonce, so that attempt fails instead of waiting (give each attempt its own callback guard, ignore credentials whose nonce is not this attempt's before settling); AD6-2, decode the signature inside the refuse() path so a bad-length signature gives "ID token refused: malformed". security.md to say v0.6.0 and v0.7.0 are attested (da5d762).
- Safari sign-in (cl-1.google.conductor gen 5, 13 Dec 19:05Z; Dinis confirmed the health check's fix 28861a2 "has worked", as relayed). G17 v0.7.0 already calls requestAccessToken synchronously from signIn()/grant() (no await before it); the failures were pages awaiting first (GIS load, IndexedDB). For every consumer:
  - AD8-1: GoogleApiError gets a `reason` from GIS error_callback (popup_failed_to_open -> 'popup_blocked', popup_closed -> 'popup_closed', else 'unknown') and 'gis_missing' when GIS is not loaded; messages unchanged. Pages stop matching message text (the health check does today).
  - AD8-2: export loadGis() (one script tag for https://accounts.google.com/gsi/client, one promise) to call at page load, never in the click.
  - AD8-3: test that signIn() and grant() reach requestAccessToken before returning (no microtask in between), on the fake GIS.
  - AD8-4: README "Safari": call signIn()/grant() first in the click handler and await nothing before; on reason 'popup_blocked' offer a "Continue with Google" button whose tap asks again.
  - Tool sites (Gmail, Calendar, Drive, Appdata test page) and Health metrics: each keeper checks its click handlers for an await before signIn()/grant().
