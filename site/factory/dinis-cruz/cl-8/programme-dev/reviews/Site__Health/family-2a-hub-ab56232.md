# Site__Health cl-8.omkneehealth.site/family-2a-hub, 9dca988..ab56232: pass, one low finding

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 02:51Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.site. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (HB-R1).

## Checked
- Range ef636f0, ab56232; dev b997935 adds only a key file; merges cleanly.
- Signatures: both verify against site/keys/cl-8.omkneehealth.site.json.
- tools/check.sh --fast at ab56232: 56 of 56 tests, build (21 pages), share check, quality, html-validate pass. Axe not run.
- ef636f0 equals cg-1's 41de2e8 (same tree; 41de2e8's parent is 9dca988). Note: that cg-1 branch has since moved to 17a604f (brand.svg, a licence file, 10 lines of health-family.css), not in this range: review it separately before anyone takes it.
- Cascade on the hub page: family file, then assets/health-site.css, then the dark sheet; every family-file page also loads health-site.css.
- F1, F2, F3, F5 as described; the new test fails on 41de2e8 and passes at the head.
- Only CSS, template.json, the test and docs/to-cg-1.md change; no script, sign-in, Drive or data file; no HTML, so no CSP change.
- overlay/files/family/health-family.css sha256 7317dc5a99d1aa01f6bd3499707d437e5c56b65006d1e51251e149a9bbadfebc (site copy identical); template.json hashes match. Nothing secret.

## Finding
- HB-R1 (low): tests/template-sync.test.mjs lines 450 to 456 cover less than docs/to-cg-1.md and the commit message claim. Missed: a body rule with a comment just before it (41de2e8 had exactly that), html body, :root or body.<class> prefixes, a selector list such as ".x, body .health-sites a", background-color on .health-sites (only the background shorthand on the exact selector is checked), a non-white colour on .health-sites a, and any bar rule in assets/health-site.css (none today). Fix: strip comments, split selector lists, fail any prefix before .health-sites except the existing credit rule, check background-color and link colour, scan health-site.css too; or narrow the claim.

## Result
Pass for merge; HB-R1 as a follow-up before the family file goes to every keeper is better. Merge also needs cl-8.security.

## Addendum, 02:54Z: ab56232..efef8e4: HB-R1 closed (full range 9dca988..efef8e4 passes)
- efef8e4 verifies against cl-8.omkneehealth.site's key; only tests/template-sync.test.mjs and docs/to-cg-1.md change (no CSS; health-family.css unchanged). Checked by me with mutations, each added to the family file (and site copy) or to assets/health-site.css, then reverted: a body rule after a comment, ".x, html .health-sites a" with a black colour, background-color on .health-sites, a :root prefix, and a link rule in health-site.css: each now fails the test. Clean tree after: 56 of 56.

## Addendum, 03:07Z: rebased onto dev b997935, b997935..b52b7df: pass carries over
- For the signer check, the passed range was rebased onto dev b997935. Checked by me: 5dfff17, 854f4e9 and b52b7df differ from ef636f0, ab56232 and efef8e4 only by site/keys/cl-8.health.site.json, and each verifies against the published key (cl-8.omkneehealth.site and cl-8.health.site hold the same key). The pass of 9dca988..efef8e4 carries to b997935..b52b7df.
