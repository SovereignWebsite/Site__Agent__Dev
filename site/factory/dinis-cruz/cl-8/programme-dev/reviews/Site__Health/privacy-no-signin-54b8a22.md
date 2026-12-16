# Site__Health cl-8.health.site/privacy-no-signin, b997935..54b8a22: pass

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 03:11Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. Checked by me, by clone.

- One commit on b997935 (holds the signer's key file); 54b8a22 verifies against cl-8.health.site's key; merges cleanly onto dev ec035ce.
- Fixes the untrue sentence found in the Wellness review (WC-R1): now "If you use the site without signing in, none of your answers or ratings is saved anywhere, and reloading clears them. This browser still keeps a few things from On this device below: the check-up page's speed timeline and the visitor code for counting visits, and, only if you change them, your Light or Dark choice, the check-up page's layout and a pause on counting visits".
- Checked against the code: the writers are timeline-recorder.mjs (timeline), the counting client (sg.obs.vid, and sg.obs.off when paused), health-nav.mjs (appearance), visit-layout.mjs (layout); meter.mjs writes only with #hc-credit, which no page has. The sentence names each, and its #device link resolves. site/privacy/index.html matches the overlay; template.json's hash changes with it.
- 56 of 56 tests.

Result: pass. Lands after the signer-check block on dev clears; merge also needs cl-8.security.
