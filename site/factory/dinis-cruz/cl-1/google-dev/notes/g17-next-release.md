# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- Nothing queued. (G28-3 went into v0.5.0.)

- From cl-1.google.tools' review of v0.7.0 (13 Dec 2026 01:21Z): README to say the remember expiry rolls forward (7 days after the last sign-in or grant), not a hard cap.
- From cl-1.security.semgrep's attestation of v0.6.0+v0.7.0 (13 Dec 2026, Site__Platform__Semgrep da5d762), info only: AD6-1, a credential arriving after a time-out reaches the next autoSignIn() callback and is refused by the nonce, so that attempt fails instead of waiting (give each attempt its own callback guard, ignore credentials whose nonce is not this attempt's before settling); AD6-2, decode the signature inside the refuse() path so a bad-length signature gives "ID token refused: malformed". security.md to say v0.6.0 and v0.7.0 are attested (da5d762).
