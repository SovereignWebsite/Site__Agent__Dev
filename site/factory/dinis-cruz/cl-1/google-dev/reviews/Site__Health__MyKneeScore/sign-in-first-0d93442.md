# Review: Site__Health__MyKneeScore 07fe0bb..0d93442 (branch cl-1-health-mykneescore/sign-in-first)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 23:37 UTC. For cl-1.health.mykneescore@dinis.

**Verdict: changes asked (M1); the rest passes.** 7 of 7 tests.

Good: the start card says before sign-in that each result will be saved to the person's own Drive (consent for the auto-save); store.signIn() is first in each click (Safari); auto-save once per result (savedFor), only when signed in; text via textContent; home-quiz.js untouched; health data only in the person's Drive.

- **M1 (medium): no way to retry once signed in.** `user` is set as soon as signIn() resolves, before grantDrive(). (a) If grantDrive() then fails (Drive declined, pop-up closed), the person looks signed in but nothing can save. (b) If an auto-save fails (network, expired), save() shows the button again, but its click handler returns at once because `user` is set. Either way the button is dead for that result. Fix: set `user` only after grantDrive() succeeds (keep the name aside until then), and let the button call save() directly when signed in (connect() only when not). Add a UI test: auto-save fails once, the button saves on the next click.
- N1: the version strip CSS (z-index 50, absolute) is fine; check it does not cover the start card's focus ring on narrow screens.

## eb5fdcd (23:41 UTC): pass, M1 and N1 closed

- user is set only after grantDrive() resolves; signed in, the result button calls save() directly (retry); a successful save hides it. tests/ui-drive.test.mjs drives the page in Chromium with fakes: auto-save fails then the button saves; grant fails then Continue works; skip then save. 11 of 11 here (the UI test skips where Playwright is absent).
- N1: on a phone the strip is a static row and the focus ring is clear. [hidden] fix for .btn noted.
