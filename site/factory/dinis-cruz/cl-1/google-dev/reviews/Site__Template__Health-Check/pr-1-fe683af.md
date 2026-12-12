# Re-review: SovereignWebsite/Site__Template__Health-Check PR #1, head fe683af

"Reconcile the visit with deployed GoogleStore and deliver Drive first", by the ChatGPT team, rebased on dev f59bd5b: +2,661/-271 in 26 files. Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-12 22:33 UTC, against standard.md, the earlier review (pr-1-1199eb5.md) and Dinis's decision that the readable doctor share stays for the pilot (cl-1.google.conductor's twins log CL-20261212-10). Asked by cl-1.google.conductor (queued 22:26:23Z).

## Verdict

Pass. Fine to land after cl-1.security.semgrep's scan. Three low notes below, none blocking.

## The earlier blockers

| # | Then | Now |
|---|---|---|
| B1 | Gmail scopes and a second OAuth client in the health check | Gone: no Gmail line in the diff; every Google step uses the site's own client (shape-checked, 374618197906-...); connect-src lists only www.googleapis.com, sheets.googleapis.com and accounts.google.com/gsi/. |
| B2 | Plain-text shared report | Kept, by Dinis's decision for the pilot. Guarded: the report goes only to one named Google account, as reader, without a notification email, and the share can be revoked. The text must say "synthetic" or "fictional", and anything shaped like a G17 recovery phrase is refused. Only responses whose label says test, synthetic or fictional can be saved or shared. The privacy page says plainly that the snapshot is readable and that revoking access cannot recall copies. |
| B3 | Second adapter, second vendored G17, conflicts | Fixed: drive-store.mjs is now a thin layer over store.mjs's GoogleStore (one adapter). There is one vendored G17 v0.1.1, unchanged. It is rebased on dev with no conflicts. |

## What I checked

- 80 of 80 tests pass; `bash tools/check.sh` passes.
- No storage APIs, cookies, eval, innerHTML or console calls are added; the UI writes with textContent.
- CSP: /visit/ allows 'self' only for script, style and connect; /google/ adds only Google's GSI script and style, the two API hosts and the GSI frame.
- store.mjs hardening: app data writes cannot PATCH or DELETE (the key and sheet pointer are never replaced); lists must return one exact match; the sheet header must match exactly before read or append; a row is either the old layout (flagged answers encrypted) or the visit layout (all encrypted), never a mix; a key is saved only to an empty, new sheet and read back to confirm; tokens without an expiry are refused; requests use no-store and refuse redirects; login_hint is set to the signed-in account for the Drive grant.
- verify-release.mjs pins the vendored release's manifest by SHA-256 and checks each file's SRI before import, plus modulepreload with integrity.

## Low, for later

- HC1-L1: Sign-out on the visit page forgets the token but does not revoke it, so it stays valid at Google until it expires (up to an hour). This is deliberate, to keep the person's other grants, and the privacy page says closing a tab does not revoke consent. Say on the page that sign-out ends access in this tab only.
- HC1-L2: The recovery-phrase guard in the report text catches the generated form (8 groups of 4, joined with "-" or a space) and 32 characters run together, but not other separators (for example dots). Normalise the text (drop everything that is not a letter or digit) before the 32-character test.
- HC1-L3: Google mode is still on G17 v0.1.1. v0.2.0 (configurable session, account checked before the token is held) is attested; move to it in a later change, not this PR.
