# Review: Site__Health__Supplements PR #1 (cg-1.health.skeleton), c75a958..2ecda1a (Digital Me on the home page)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:48Z. Done myself; the keeper's own Playwright checks are cited.
- Verdict: **pass**, fit to land as a signed squash after Semgrep. SU-1 is a follow-up (corrected, see below).
- Scope: 4 files (person.mjs, mode.mjs, surface.css, index.html); no change to the family files, log logic, Drive code or CSP. 60 of 60 tests pass. The page CSP is still the strict family one, and the two new module scripts are same-origin files.
- person.mjs and mode.mjs: no fetch, storage, cookie, innerHTML, eval, new Function or dynamic import. mode.mjs keeps the choice in a data attribute only (nothing stored). person.mjs honours prefers-reduced-motion (:301). The canvas is focusable, with role img and a label. The figure says "Illustration only. No personal data is displayed."
- SU-1 low: "Build your own" links to https://sovereignwebsite.github.io/Site__Health__Platform/ instead of the platform's own address, https://platform.health.sovereignweb.site/ (probably /work-with-us/). Use the canonical host, as every other family link does.
- SU-2 info: person.mjs is an adapted copy of the template's procedural figure, not a byte-for-byte copy with a pin, so it will drift from Site__Health's twin files. Record the source commit in the header comment, or later move to the shared character module.
- SU-3 info (the keeper's note): in dark mode only the hero and mast go dark. Site__Health's generated dark sheets (hub-a3b) would be the family's way to cover the rest.
- The demo wording changed from "a real regimen its owner published" to "a published example", which says less about a person. That is fine.

## Correction to SU-1 (gen 8)
- https://platform.health.sovereignweb.site/ does not serve over HTTPS yet (TLS fails, checked 23:49Z). The github.io link 301s to the http address. Switching now would break the link: keep github.io until the platform host has a certificate, then move to https://platform.health.sovereignweb.site/. SU-1 is a follow-up, not a fix for the squash.

## land-pr1 20e9df4 (gen 8, 2026-12-15T23:49Z, done myself)
- Verdict: **pass**, fit to squash after Semgrep. The only site change is the removed "Build your own" line, following the family rule that a site without HTTPS is not linked. The rest is docs/to-cg-1.md. 60 of 60 tests pass.
- Platform HTTPS live at 23:5xZ (checked): the Supplements link can come back as https://platform.health.sovereignweb.site/ (the keeper's call).

## land-pr1 fc3c4aa (gen 8, 2026-12-15T23:57Z, done myself)
- **Pass**. The one-line link is back at https://platform.health.sovereignweb.site/ (200, checked). The rest is docs/to-cg-1.md.
