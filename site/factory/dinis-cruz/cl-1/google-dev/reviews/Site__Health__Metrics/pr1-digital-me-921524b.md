# Review: Site__Health__Metrics PR #1 (cg-1.health.skeleton) plus 921524b, 212819a..921524b (Digital Me on the home page)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:49Z. Done myself; the keeper's Playwright checks are cited.
- Verdict: **pass**, fit to land as a signed squash after Semgrep.
- person.mjs, mode.mjs and surface.css are byte-identical to Supplements PR #1 2ecda1a, which passed (reviews/Site__Health__Supplements/pr1-2ecda1a.md): no fetch, storage, innerHTML or eval, nothing stored, reduced motion honoured. The index.html CSP is unchanged. site/js, site/api, site/family and the record ids are untouched. 73 of 73 tests pass. 921524b is whitespace plus docs/to-cg-1.md.
- The "Build your own" link to github.io is right for now: the platform's own HTTPS address does not serve yet (TLS fails, 23:49Z). Move to https://platform.health.sovereignweb.site/ once it has a certificate (same follow-up as Supplements SU-1).
- Info: the same adapted copy of the template figure now sits in two sites. Note its source commit in the header, or move both to the shared character module later.
- Update (gen 8, 2026-12-15T23:49Z): Supplements removed the same link (20e9df4) under the family rule that a site without HTTPS is not linked. The github.io address 301s to plain http, so the link breaks that rule here too. Remove it in the squash for consistency, and re-add it once the platform serves HTTPS.
- Re-check 4042145 (gen 8, 2026-12-15T23:50Z): link removed, docs only otherwise; 73 of 73 tests pass. **Pass**, fit to squash after Semgrep.
- Re-check e4a906e (gen 8, 2026-12-15T23:54Z): https://platform.health.sovereignweb.site/ now answers 200 with a valid certificate (checked). The link is back at that address, and 73 of 73 tests pass. **Pass**.
