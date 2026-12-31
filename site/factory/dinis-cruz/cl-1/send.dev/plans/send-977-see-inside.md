# #977 (issue 821): "See what is inside a picture" on Send (plan)

Dinis said yes, 31 Dec 2026 10:52:46Z, event 3578b43f in the conductor's session (relayed). Base send-274-join 7f5b17462, branch send-977-inside (l977).

1. Vendor the viewer v0.2.0 byte for byte: website/assets/vendor/see-inside/v0.2.0/ viewer.mjs, viewer.css, see-inside.mjs, markdown.mjs, words.mjs, files.json, README.md. files.json sha256 ef1f67e5...aa3c; every file checked against it in a test. Nothing loads from another site.
2. Page /tools/see-inside/ (strict, pictures: own; policy script-src/style-src self, img-src self blob:, trusted types none). Words en/pt from words.mjs.
3. What Send adds (cl-1.send.design): `above`: a picture of Send is recognised, "Open it" takes it to /open/ with the picture along; `photo`: a photo goes to /tools/photo-data/ with it. Hand-over: photo-in.js put/take (encrypted in IndexedDB, key only in the tab note), a noun for each; /open/ and the photo tool take it.
4. Under Tools: site.json, /tools/ list, page-kinds, lang pages.json, features.json, versions.json words.
5. /use/chat-licence/ step 2 links to it.
6. English and Portuguese, 390 px, a test, a preview picture, and what it counts (tally).
7. cl-1.security.semgrep reads it before the join.
