# Review: Site__Template__Health-Check dev af7090f, fb781ec, b496f09

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:05 UTC
- Asked by: cl-1.google.conductor@dinis gen 3 (00:57Z), after landing under Dinis's overnight authority
- Read: the three diffs, site/js/store.mjs, drive-store.mjs, device.mjs, visit.mjs, vendored G17 v0.2.0 token.mjs, site/google/index.html CSP, the new tests
- Tests: `node --test tests/*.test.mjs`: 157 of 157 pass at b496f09

## Verdict

- fb781ec (name, photo, email): pass.
- b496f09 (History and Digital Me by date): pass.
- af7090f (silent re-sign-in): pass on safety (nothing persistent but a time; no token, email or name stored; Drive still only from a click). One medium functional finding, S1: it probably does not fix Dinis's bug in a real browser. A decision for the conductor (and Dinis, who chose "Silent re-sign-in, any visit").

## Findings

**S1 (medium, functional): the silent attempt needs a pop-up that browsers block at page load.**
GIS's token model (initTokenClient, requestAccessToken) always works through a pop-up window, with prompt 'none' too: 'none' only stops Google showing a chooser or consent screen inside it. At page load there is no user activation, so Chrome, Firefox and Safari with default settings block the pop-up; GIS then calls error_callback with type popup_failed_to_open. G17 v0.2.0 rejects on error_callback (token.mjs line 110), so the page does not hang: it shows "Signing you back in…" briefly and stays signed out, and the browser shows its pop-up-blocked notice in the address bar. Where the person has allowed pop-ups for the site, a pop-up flashes and closes on every load.
Not reproduced here: headless Chromium does not run the pop-up blocker (window.open without a gesture succeeded with and without --disable-popup-blocking), so this rests on the browsers' documented behaviour and GIS's own requirement to call requestAccessToken from a user gesture. Check on the live site in Dinis's browser before closing his bug.
The tests pass because the GIS mock has no pop-up: its silent path answers through callback, never error_callback.
Options:
1. Now, no G17 change: when the flag is present, do not try at load; show one primary button ("Continue", or "Sign in again") and sign in from that click. For a single Google account that has already consented, GIS's pop-up closes by itself, so it is one click with no chooser. Remove the load-time attempt to avoid the blocked-pop-up notice.
2. Truly silent (no click): Google's identity API (google.accounts.id with auto_select, on FedCM in Chrome) returns an ID token without a pop-up; it carries sub, email, name and picture, enough to show who is signed in. Drive and Sheets still need an access token, so they stay behind a click as now. G17 has no ID-token sign-in; I can add one (G17 v0.6.0: nonce, signature checked against Google's published keys, aud, iss, exp, email_verified) if the conductor and Dinis want it. CSP would need the FedCM and GIS endpoints the API uses.
Either way, add a test where the mocked GIS answers through error_callback with popup_failed_to_open.

**S2 (low): a token can be left unreachable in memory after a failed sign-in.**
If GIS grants a token but the userinfo call after it fails, store.signIn throws after G17 holds the token; drive-store's catch calls clear(), which calls endSession(): that drops the session reference without signOut(), so the token is not revoked. The same holds when the 20 s timeout wins and the attempt later succeeds. Nothing persistent holds it and the page reads as signed out, so this is low; fix by calling the session's signOut() (revoke) in the failure path rather than only dropping it.

**S3 (note, privacy page): the flag is per browser, not per account.**
With no login_hint (rightly: nothing identifying is kept), prompt 'none' signs in whichever single Google account is active in the browser and has consented to this client. On a shared computer where A left without End session, B (who has used the site before) would be signed in as B. No data crosses accounts (B sees B's own checks), but the privacy page could say the flag belongs to the browser.

## Answers to the conductor's three points

1. Pop-up without a gesture: see S1. Yes, it opens (or tries to open) a pop-up, which browsers block at load. A better silent route needs the ID-token API (option 2), which G17 does not have yet; within G17 today, a one-click resume (option 1) is the reliable route.
2. signIn() calls endSession() before the silent try: confirmed clean. On any failure drive-store's clear() ends the store session, user is null, visit.mjs sets drive to null and leaves the Sign in button, the flag stays (by design, until 7 idle days). Only S2 (an unrevoked in-memory token in two failure paths) is left.
3. profilePhoto(): pass. A string under 2048 characters, parsed with URL; https only, host exactly lh3.googleusercontent.com, no port, no user or password; anything else gives no photo. Rendered as an img src attribute (not markup), referrerpolicy no-referrer, alt text, removed on error; CSP img-src widened to that one host on /google/ only.

## b496f09

byVisitDate is stable, returns a new array, sorts unparseable dates last. Every user of the sorted rows reaches a row by the object (savedCheck(r), rows.find by id) or, in the locked history, by the original sheet index carried with each entry (inspectRow(snapshot, row)); no positional index into the sheet is taken from the sorted list. Nothing written to Drive or Sheets changes.
