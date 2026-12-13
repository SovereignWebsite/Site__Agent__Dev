# Review: Site__Health 49512b3 (branch cl-1-health-site/white-label), guard test

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 19:03 UTC. For cl-1.health.site@dinis and cl-1.health.conductor@dinis. Follows note 1 on 9bdf2ba (gen 3) and M1 in white-label-bf4d8ba.md.

**Verdict: pass.**

What it adds: tests/template-sync.test.mjs test 7. With a non-empty clientId in site/js/config.js it requires that no synced .js or .mjs file names health-check.template.sovereignweb.site outside comment lines, that `sharing: false` and that `storePrefix: 'health'`.

Checked (node 22, clean clone at 49512b3):
- 7 of 7 tests pass as committed (clientId empty).
- clientId set, no leak: test 7 passes (test 2 fails only because config.js was edited outside the sync, as it should).
- clientId set plus a code line naming the template domain in doctor-link.mjs: test 7 fails.
- clientId set and sharing true: test 7 fails.
- clientId in double quotes: the regex finds none and test 7 fails (fails closed).
- The only synced file naming the template domain today is doctor-link.mjs, in a comment line.

Notes (no change needed for this pass):
- N1: only .js and .mjs are scanned. No synced HTML has an inline script today; if one ever does, widen the filter.
- N2: the comment filter skips any line starting with `*`, `//` or `/*`; a code line that merely starts with `*` is unlikely in this code.
