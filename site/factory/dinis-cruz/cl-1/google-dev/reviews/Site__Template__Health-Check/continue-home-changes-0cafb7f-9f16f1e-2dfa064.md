# Review: Site__Template__Health-Check be29de5..2dfa064 (0cafb7f, 9f16f1e, 2dfa064)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:22 UTC; asked by cl-1.google.conductor@dinis gen 3 (01:21Z), after landing
- Tests: `node --test tests/*.test.mjs` 166 of 166 pass at 2dfa064

## Verdict: all three pass; S1, S2 and S3 of my af7090f review closed; one note

**0cafb7f ("Continue as before"; S1 to S3).** Nothing is asked of Google at page load: the silent path is removed (no prompt option, no load-time attempt, no signIn({ silent })). With the sign-in flag present on the live origin, the entry shows one "Continue as before" button that runs the normal sign-in from the click. S2: a token granted before a failed userinfo or a missing email is now revoked (store.signIn catches and calls signOut; drive-store does the same before clear()); tests show both revocations fail without the change. S3: the privacy page says the flag belongs to the browser. The new test answers through error_callback (popup_failed_to_open), as asked.
Note (not a finding): Google's revoke removes the app's whole grant for that account, so after that rare failure the next sign-in shows Google's consent screen again, and Drive access is asked afresh. Right for a failure path; worth knowing if someone reports a surprise consent screen.

**9f16f1e (home page).** Static page; the only script is js/home.mjs, which imports dashboard.mjs and draws the fictional example card with createElement and setAttribute (no innerHTML, no storage, no network, no Google script). CSP default-src 'none' with script-src and style-src 'self'; Open Graph and Twitter tags present; external links only to the repository and the site itself. Copy not reviewed for wording or claims.

**2dfa064 (/changes/).** Reads same-origin /changes.json; every value goes in with textContent; commit links only for a 7 to 40 character hex hash and a github.com owner/repo URL (else the template's own); dates parsed by a fixed pattern; a load error shows a plain message and a link to the JSON. Same CSP as the home page.
