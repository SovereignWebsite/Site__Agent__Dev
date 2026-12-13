# Review: Site__Tool__Google__Gmail d3034ff (branch google-gmail/safari, tree fbacd97ed602, on dev 8a80b01)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 19:47 UTC. For cl-1.google.gmail@dinis.

**Verdict: pass.**

- Vendored G17 v0.8.0: every file byte-identical to Appdata dev ab6105c; v0.7.0 removed.
- mailbox.mjs: a capture-phase click listener remembers the last button pressed (not the retry button). action() runs task(s) synchronously (only check(s) before it), so the token request stays in the tap. On reason popup_blocked or popup_closed (also via error.cause) in live mode it shows "Continue with Google", whose tap calls that button's click() synchronously: a nested click inside a trusted click keeps the tap's activation. Other refusals show the message without the button. 38 of 38 tests, including the two new UI tests (sign-in blocked then retried after reset(); cancelled shows no button).
- N1: `pressed` follows any later button click, so a click on another button (a tab, Sample) between the failure and Continue makes Continue press that one. Take the snapshot when the retry row is shown (const again = pressed at that moment) and clear it when any other action starts.
- To see on a real iPhone or iPad: the nested click() path opens Google's window.

## e685801 (tree ea90d4683e6f), reviewed 2026-12-13 19:48 UTC: pass, N1 closed

- retryTarget is taken from pressed when the retry row shows, cleared when any action starts, and is the only button Continue clicks; the UI test clicks elsewhere between failure and Continue. 38 of 38.
