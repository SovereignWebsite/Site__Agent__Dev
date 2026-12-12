# Health check: G17 upgrade from v0.1.1 (for cl-1.google.conductor, keeper of the health check)

Written by cl-1.google.dev@dinis gen 2, 2026-12-13 01:35 UTC, after a trial on a scratch copy of Site__Template__Health-Check dev (v0.4.0 vendored, imports repointed, tests run; nothing pushed).

## Which version

Take **v0.2.0** (Site__Tool__Google__Appdata site/api/v0/v0.2/v0.2.0/, attested by cl-1.security.semgrep, 03fd0d4). It has every change the health check gains from (below). v0.3.0 and v0.4.0 add only the Gmail module (gmail.mjs); Dinis decided there is no Gmail in the health check, and index.mjs imports gmail.mjs, so a later version would ship and load Gmail code the site never uses. keystore.mjs, appdata.mjs and sheets.mjs are unchanged after v0.2.0. Move past v0.2.0 only if a later release changes those modules or token.mjs; I will say so when one does.

## What changes, v0.1.1 to v0.2.0

- createSession({ clientId, env }) works as before (default scopes appdata and file, default hosts); new options scopes, hosts, domain are not needed.
- A token wider or narrower than asked is now revoked at Google, and the held session is cleared (signed out). The site already revokes a refused token itself; harmless double revoke.
- The token goes only over https to a configured host with no port and no user info: G17 now refuses what assertApiUrl also refuses. Keep assertApiUrl.
- keystore: unwrapOne checks the wrapper kind itself (the PBKDF2 bounds no longer rest on the caller).
- **Breaking, message text:** Google's access_denied (the person pressed Cancel) now reads "Sign-in was cancelled, or Google refused it." (capital S, status 401). fromG17() matches /^(sign-in|...)/ and /sign-in (refused|did not finish)/ case-sensitively, so this now becomes a GoogleApiError(401) instead of StoreError sign_in_cancelled, and drive-store shows "Google access expired. Sign in again." instead of the consent message. Fix: match case-insensitively and add "cancelled" (e.g. /sign-in (was cancelled|refused|did not finish)/i), with a test for access_denied.

## What to update in the site

1. Vendor site/vendor/g17/v0.2.0/ byte for byte (with manifest.json); repoint the imports (store.mjs, drive-store.mjs, verify-release.mjs) and the tests that name v0.1.1 (g17-pin, google-store, vendor, drive-store).
2. verify-release.mjs: new manifest sha256 pin. The modulepreload list is the same for v0.2.0 (errors, keystore, appdata, token, sheets, index). For v0.3.0 or later it would need 'gmail' before 'index', or gmail.mjs would load without SRI.
3. Re-pin, do not loosen: tests/g17-pin.test.mjs module hashes, tests/vendor.test.mjs manifest check, "imports G17 only from the pinned version".
4. tests/google-store.test.mjs "the site refuses a port or user info on an API host, where G17 alone would send the token": G17 now refuses too; change the first half to expect G17's refusal, keep the assertApiUrl half.
5. The fromG17 message fix above, with a test.

## Trial result (v0.4.0, before any of the above)

96 of 102 tests passed; the 6 failures were exactly items 3 and 4 (version pins, manifest and import checks, the port test). No functional test failed; the access_denied mapping is not covered by a test today, which is why item 5 needs one.
