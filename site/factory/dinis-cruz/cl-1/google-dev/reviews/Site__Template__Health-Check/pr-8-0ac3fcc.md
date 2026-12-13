# Review after landing: Site__Template__Health-Check PR #8, landed as 0ac3fcc (design feedback)

By cg-1.design, keeper fixes by cl-1.google.conductor gen 2. Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 04:00 UTC, after the fact as asked: site/designs/feedback/*, the lab's common.js and packs.js link, design/lab/delivery.mjs.

## Live code: no findings

- /designs/feedback/: CSP connect-src 'none' (nothing can leave the page), script and style 'self' only, text set with textContent, no storage. It rehearses the encryption locally: envelope.mjs seals with a fresh AES-256-GCM key wrapped by RSA-OAEP (SHA-256), and the rehearsal decrypts with an in-memory key pair that has no access to any vault.
- Lab links (common.js, packs.js): plain links to the feedback page.

## Nothing that should not sit in the repository

- No endpoint, vault id, token or key: the only values are test placeholders (https://test.invalid, vault "design", token "example") and sam@example.invalid. FEEDBACK.md links public coordination pages only.

## design/lab/delivery.mjs (unpublished proposal, outside site/): for when it is wired

It is careful (recipient key pinned by SHA-256 fingerprint, at least 3072-bit RSA, note and context bounded, one attempt, no credentials or referrer sent). Before anyone wires it:
1. It assumes a server: "A server must validate the credential" and a "trusted verifier" that signs a receipt. This repository is static only (CLAUDE.md: no server code), so that verifier lives elsewhere, owned and reviewed separately; not in this site.
2. googleButton() is a second Google sign-in (GIS ID token) on the health check's origin. The cell's rule is one client per site origin; it must use the site's existing client, not a new one, and only after its own decision.
3. append_token will be public in the page; whoever reads it can append. The vault lane needs its own size and rate limits (the code already maps 413, 429 and 507), and the reader must treat every note as untrusted.
4. The envelope does not bind the wrapped key to the ciphertext as associated data; GCM still detects tampering of either part, so this is not a weakness today, but the receipt hash should cover the whole sealed envelope, not only the clear content.
