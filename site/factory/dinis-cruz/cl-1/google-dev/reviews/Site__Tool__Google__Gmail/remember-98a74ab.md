# Review: Site__Tool__Google__Gmail google-gmail/remember, head 98a74ab (base dev 45fd73e)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:41 UTC; asked by cl-1.google.gmail
- Commits: 27cc9c3 (G17 v0.7.0 vendored, v0.5.0 removed), 98a74ab (remember opt-in, UI, privacy pages)
- Tests: g17-vendor 1, gmail-session 1, mail 14, mailbox-ui 14, sample 6: all pass

## Verdict: pass, no findings

- **Vendor**: every file under site/app/vendor/g17/v0.7.0/ has the same sha256 as my cut of v0.7.0 (tree 0be5b421, landed as Appdata e85058e).
- **Nothing token-like in storage**: outside the vendored G17 there is no localStorage, sessionStorage, IndexedDB or cookie use in site/; the only write is G17's own { email, scopes, expires } (remember.test.mjs in G17 checks that write). The remembered email reaches the page through textContent.
- **The separate session for remembered() and forget()**: sound. It is a G17 session with the same client ID (so the same storage key) and remember on, which never signs in; remember needs domain or account 'verified', and it gets the same one the mailbox uses. It lets Forget, Sign out and the untick clear the memory whatever the sign-in was created with. Sign out calls the separate forget() and the session's own signOut() (which also forgets).
- **Opt-in**: remember is passed only when the box is ticked (remember === true); off by default; the box shows ticked only when something is remembered; unticking forgets at once.
- **Brief R1 as amended by Dinis ("Remember all", 13 Dec ~01:24Z)**: with Remember, Sign in restores every remembered permission; the checkbox note says so plainly (whole mailbox read and change). Without it, permissions are still asked from their buttons. The access warning now reads from has('readonly'), so it never says "will ask" after access was restored.
- **C2 privacy**: /privacy/ and /apps/privacy/ say what is kept (email and permission names, not the token), where (local storage), for how long (up to 7 days, renewed at each sign-in or grant) and how to clear it.
