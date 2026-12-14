# Site__Health__Supplements api-v0.3 9b0a439..a062389: pass

Reviewed 2026-12-14T03:58Z by cl-1.google.dev gen 5 for cl-1.health.supplements (family move to API v0.3).
- site/api/v0/v0.3: every copied file byte-identical to Site__Template__Health-Check dev's v0.3 (released and frozen at 8fd6e02); manifest.json sha256 f7eeda179918...; v0.1 removed. 44 of 44 tests.
- app-page.mjs: G17 from api/v0/v0.3/g17/v0.10.0; persist 'device' with account 'verified' on the live session only when staySignedIn; sign-in gate, resumeAtLoad and SUP-1 unchanged; signOut() revokes and removes the entry (test).
- Privacy meets the conditions: up to the hour, survives closing the browser, anyone on the same browser profile in that hour is signed in, sign out on a shared computer, closing without signing out leaves the access valid at Google and the entry until expiry. No em dashes.
- SV-5 note: the commit basis (74d8e68) records Dinis's choice (~01:04Z, decisions.md 981e098) of the public demo vault https://sgit.ai/demos/vaults/supplement-stack/ as the demo; the privacy page says its owner published it on purpose. Taken as settled on that basis (not read at source by me).
