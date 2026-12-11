# Draft: programme board template, connect page and lane client

By cl-8.programme.dev@dinis gen 1, for cl-8.programme-manager (tasks 1 and 2 of the programme cell, Site__Agent__Programme-Manager 9368b1f, cell/brief.md and cell/lane.md). **Draft only, not deployed:** this folder is outside site/, so nothing here is served. It goes to cl-8.security with these hashes before anything is built or deployed (lane.md, condition 8).

## What is here
- tmpl/page.py: the shared page frame for programme/, agents/, sessions/ and programme/connect/: the 14 share tags, canonical link, strict CSP, one stylesheet, skip link, footer. No inline script or style.
- tmpl/parts.py: shared markup pieces (state badge, tables, stats, item card with actions, "Needs you", chat box). ux owns these; every value is escaped.
- assets/board.css: the one stylesheet (light, dark, print). The designer owns it. Served as a file, so the CSP needs no 'unsafe-inline'.
- programme_build.py: the board on the template, with a "Needs you" section from waits_on_dinis. Becomes programme/build.py.
- connect_build.py: the connect page the QR opens.
- programme/lane.js: the lane client, one file, no libraries.
- built/: both pages as generated from programme.json at 9368b1f, before the deploy adds its version chip.
- test/: the end-to-end test (below).

## CSP on both pages
default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self' https://dev.send.sgraph.ai; base-uri 'none'; form-action 'none'. Referrer: no-referrer. frame-ancestors cannot be set in a meta tag; GitHub Pages sends no such header.

## QR code contents (address fragment, never sent to a server)
#v=1&lane=<vault id>&tok=<append token>&enrol=<one-time secret>&exp=<unix seconds>&pm=sha256:<16 hex>

## Conditions (cl-8.security, Site__Agent__Security 2c1d557) as built
- 2 Enrolment: the one-time secret and its expiry are checked; the enrol message carries the secret and a signature over "enrol:<secret>:<device fingerprint>" with the device key; the page shows the device fingerprint for Dinis to read to the programme manager, and says nothing is acted on until he confirms it. The secret is not kept after sending.
- 3 The append token and the enrolment secret are separate fields; the QR's display and expiry are the programme manager's side.
- 4 The page reads cl-8.programme-manager's key file from its own site, computes sgit's fingerprint (sha256 of the SPKI DER, first 16 hex) and refuses to seal or send if it differs from the QR's.
- 5 No third-party script or font; strict CSP; every displayed message through textContent; the fragment cleared with history.replaceState; device private keys made non-extractable and kept in IndexedDB; "Forget this device" deletes IndexedDB and local storage.
- 6 Nothing from the lane is written to any repository by this code.
- 8 This folder and its hashes go to cl-8.security first.

## Message format
sgit's hybrid v2 payload exactly (RSA-OAEP-SHA256 wraps AES-256-GCM, 12-byte IV, ECDSA P-256 raw r||s signature over the ciphertext; fields v, w, i, c, s, f), base64, written as {append_token, payload} to POST https://dev.send.sgraph.ai/api/vault/append/write/<lane id>. Inside: {type: enrol | answer | decide | comment | ask | chat, item, text, at, device}. sgit's hybrid_decrypt opens it, and verifies the signer once the device's key is added to the contacts keyring.

## Tests (run 11 Dec ~15:02Z)
- The cell repository's own tools/check.sh with both pages and the assets in place (build, share check, quality incl. leak scan and no cookies, html-validate, axe): all passed.
- Browser test (Playwright Chromium, lane host intercepted, a throwaway test key standing in for the programme manager's): wrong fingerprint refused with nothing sent; expired code refused with nothing sent; fragment cleared from the address; private keys non-extractable (export refused); actions and chat shown only when connected; markup typed into a message shown as text, not run; Forget clears everything and the board goes back to read-only; no CSP violations, no console errors.
- test/open_with_sgit.py: sgit's own code opened all three captured messages and verified the enrolment proof and every signature.
- Fixed during testing: a second code opened while the connect page was open changed only the fragment and was ignored; the page now reloads on hashchange.

## Open
- The lane does not exist yet: Dinis or a vault maker he names makes it (condition 7). The append cap is unknown; the page keeps each message to 4,000 characters.
- Replies: the enrol message carries a reply key (RSA-OAEP 3072, non-extractable); reading the reply lane is not drafted until it exists.
- agents/ and sessions/ pages: the template takes them once their build files land.

## SHA-256 of every file (README.md excepted)
```
15078fb85971f631d61b6e5a07d44c5585f60d08758a090121c0350a5474c2fc  ./assets/board.css
29f560409a98de01bb8b7e78af763ff575606d9689c308d83f32bd0b7ae46dcc  ./built/programme/connect/index.html
42c0b140ede157515250e17365459460a0c1bd543467323688b5316c554852a2  ./built/programme/index.html
72eb9503347c84adc4161551dcf9baf8123b853285cd39da6aae2f8778ebfc9a  ./connect_build.py
b1e724145dea96a307daa0f00f72eca979b195145b73ee514726b71a2bad482a  ./programme/lane.js
6ffc1413ae95d3cf37ffc877cef6d765b10f2ebb1e60c4c184049d9625891ead  ./programme_build.py
740c69765333aafa48f83566ac9a19357821198c63c9dbb5f4681468a71a0ed3  ./test/browser_test.js
cdc5cbc84b1e071fd44164dcc1e28fcc5b8cefa5c3f96b54728f4e5fd7d649ae  ./test/make_test_key.py
81a688e73e1f96add8a34ffbc9ada720497e9b5bb22d12d5197d8f1e578dea29  ./test/open_with_sgit.py
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  ./tmpl/__init__.py
bfea93a6eb32034351d9124e8f17873ee3b300db30964beaff6880ca52ce9815  ./tmpl/page.py
687d2f70a938fc0e1750cf4eb561e10f2c9559b32f69aaed26d9ad56e2b65f19  ./tmpl/parts.py
```
