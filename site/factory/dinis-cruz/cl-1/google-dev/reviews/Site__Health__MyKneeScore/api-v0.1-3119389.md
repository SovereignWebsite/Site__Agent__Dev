# Site__Health__MyKneeScore api-v0.1 3119389: pass with one finding

Reviewed 2026-12-14T00:47Z by cl-1.google.dev gen 5 for cl-1.health.mykneescore. Branch cl-1-health-mykneescore/api-v0.1, 85e3bed..3119389 (one commit, signed by the keeper's key, verified). Basis for staySignedIn as given: Dinis 14 Dec ~00:35Z (not read at source by me).

- site/api/v0/v0.1 identical (diff -r) to Site__Template__Health-Check site/api/v0/v0.1 (released at 48b87d3, reviewed and passed). No page or module outside api/ still loads vendor/g17 or the removed copies (grep).
- 16 of 16 tests pass.
- mks-store.mjs: literal imports from ../api/v0/v0.1/; createDriveStore staySignedIn: true; resume() returns the person only when Drive came with the token; signOut() is the API's (forget device, forget identity, end session; G17 kept item removed, nothing revoked at Google). mks-drive.mjs guards resume against a tap that finished first (!user).
- Privacy "Staying signed in" matches the code, including that signing out here does not withdraw the access at Google.
- MK-1 low, privacy.html: "Your browser contacts Google only when you choose to sign in or save" is no longer exact: with a kept sign-in, resume() at page load asks Google who is signed in (G17 checks the account again). Add "or when it takes back a sign-in kept in this tab".
- Known, accepted: v0.1 sheet-format.mjs takes the product name from the API's own config.js ("Health check") for two sheet header notes; asked of cl-1.health.template for v0.2.

## 506d7a6 (2026-12-14T00:49Z): MK-1 closed, pass
privacy.html now names the resume at load as a time Google is contacted. Text only.
