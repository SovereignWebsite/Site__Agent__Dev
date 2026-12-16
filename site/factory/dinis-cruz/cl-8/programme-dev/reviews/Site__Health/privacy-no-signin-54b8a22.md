# Site__Health cl-8.health.site/privacy-no-signin, b997935..54b8a22: pass

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 03:11Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. Checked by me, by clone.

- One commit on b997935 (holds the signer's key file); 54b8a22 verifies against cl-8.health.site's key; merges cleanly onto dev ec035ce.
- Fixes the untrue sentence found in the Wellness review (WC-R1): now "If you use the site without signing in, none of your answers or ratings is saved anywhere, and reloading clears them. This browser still keeps a few things from On this device below: the check-up page's speed timeline and the visitor code for counting visits, and, only if you change them, your Light or Dark choice, the check-up page's layout and a pause on counting visits".
- Checked against the code: the writers are timeline-recorder.mjs (timeline), the counting client (sg.obs.vid, and sg.obs.off when paused), health-nav.mjs (appearance), visit-layout.mjs (layout); meter.mjs writes only with #hc-credit, which no page has. The sentence names each, and its #device link resolves. site/privacy/index.html matches the overlay; template.json's hash changes with it.
- 56 of 56 tests.

Result: pass. Lands after the signer-check block on dev clears; merge also needs cl-8.security.

## Addendum: 54b8a22..f44b0a0: pass (range b997935..f44b0a0)
- Checked by me. f44b0a0 verifies against cl-8.health.site's key; same sentence only (overlay, site copy, template.json hash): the visitor code is "a random code that holds no name, email address, answer or rating and is used only to count visits". True against site/assets/obs/sg-obs.js v1.4.0: the id is 8 random bytes (crypto.getRandomValues) stored with a date, only the id is sent, renewed after 30 days, deleted under Do Not Track, GPC or Pause, never a cookie. The decision to go live with it is Dinis's (relayed); this review covers only that the words match the code.

## Addendum: f44b0a0..52df75a: pass (range b997935..52df75a)
- Checked by me. 52df75a verifies against cl-8.health.site's key; one policy line (overlay, site copy, template.json hash): a campaign or source name, "the first of ?via=, utm_campaign or utm_source; letters, digits, dot, dash and underscore only, at most 40", which matches sg-obs.js line 39 (the client also lowercases it; not stated, not untrue). No "No person's data is used or kept" sentence in site/ or overlay/. 56 of 56. abp.json left for Dinis.
