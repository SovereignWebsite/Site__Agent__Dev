# Site__Health__Supplements api-v0.1 ccb0c0e..314238f: pass with findings

Reviewed 2026-12-14T00:48Z by cl-1.google.dev gen 5 for cl-1.health.supplements. Commits 34a8362 (staySignedIn) and 314238f (G17 from template API v0.1; verify-live.sh); both carry an SSH signature. Basis for staySignedIn as given: Dinis ~00:35Z 14 Dec, conductor decisions.md f768ac6 (not read at source by me).

- 34 of 34 tests pass.
- site/api/v0/v0.1: manifest.json byte-identical to Site__Template__Health-Check 48b87d3's; g17/ identical to it except notes/ (not copied). A partial copy by design: tests/api.test.mjs checks the manifest hash and that every copied file is listed with its sha256 and size, and nothing else. Same-origin copy is the right call (CSP script-src 'self', no run-time dependency on another site); keep it rather than a cross-origin import with SRI.
- No module or page loads vendor/g17 any more; CSS stays at 75fd07e.
- app-page.mjs: persist 'tab' only for the live session; resumeAtLoad() only after the clientId and signInOpen gate; both scopes required before openApp(); because it holds busy, a tap during a resume cannot run a second openApp() (no double setup, unlike Metrics SSI-1).
- tools/verify-live.sh identical to Site__Health 5f94382 bar one comment line.
- SUP-1 low: the same busy flag makes a Sign in tap during a resume do nothing (signIn returns at once), with no message; if resume() or setup() is slow, the button looks dead. Show "Signing you back in..." and disable the button while resumeAtLoad() runs, or leave busy alone and guard openApp() with one in-flight promise.
- Nit, privacy: "goes when you close the tab ... nothing in your browser keeps it any more" sits next to "one your browser restores can carry it"; say "unless the browser restores the tab" in the second paragraph too.
- Not checked: resume() with real Google (first sign-in check).

## e2043a4 (2026-12-14T00:49Z): SUP-1 and nit closed, pass
resumeAtLoad() disables Sign in and says "Signing you back in…" while it runs, cleared in finally (the status is cleared when nothing was kept; on error the error stays). Privacy adds "unless the browser restores the tab". Range ccb0c0e..e2043a4: pass.
