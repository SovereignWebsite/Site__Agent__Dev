# Re-review: Site__Template__Health-Check 231bc9e (fix for HC67-1 to HC67-4)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T08:58Z, done myself.
- Verdict: **pass**. HC67-1 to HC67-4 closed.
- Tests: 586 of 586 pass (`node --test tests/*.test.mjs`); `api-release check` ok.
- HC67-2: `readNow` now returns `kept` (lastTrusted) for untrusted reads. A stale list with no kept list is `behind`, so it is treated as unknown and `change()` refuses with seen_unknown and a clear message. Mutant (drop `if (behind) unknown = true`, in both copies): 4 tests fail.
- HC67-3: `grantAgent` re-reads seen and the merged list after `change()` and fails 'revoked', dropping the grant it made. Mutant (skip the re-check): 1 test fails.
- HC67-1 and HC67-4: per the author, 15 mutants (including the seven left unpinned last round) are killed by tests/review-hc67.test.mjs. I did not re-run all of them; I re-ran the two above.
- Noted, accepted: a device forget refused with seen_unknown keeps its pending removal and applies it at a later connection (HC64-3 design).
