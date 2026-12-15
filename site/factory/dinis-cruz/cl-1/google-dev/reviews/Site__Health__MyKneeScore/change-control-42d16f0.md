# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/change-control, 16072fe..42d16f0 (release articles)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T19:12Z. A read-only sub-agent checked the articles' claims against the repository's tags and commits, my review records and now.md. I checked the main finding at source myself: tag v0.1.27 is 06b150a, v0.1.29 is e8e2c4f, and dedea96 (the MKS-22 and MKS-23 fix) is in v0.1.29 but not in v0.1.27.
- Verdict: **fix before others rely on it.** The version and commit tables match tags v0.1.17 to v0.1.30, and the test counts, finding ids and severities are right. There are no em dashes, and no private person is named. But seven claims are wrong and eight have no source. About 120 claims were checked, about 105 of them correct.

## Wrong (fix)
- CC-1 (2026-12-15.html): "Findings fixed before release in this range: MKS-7 to MKS-23." This is not so:
  - MKS-9 and MKS-10 are info findings, never fixed.
  - MKS-12 shipped open in v0.1.23 and was fixed in v0.1.25.
  - MKS-13 and MKS-14 shipped in v0.1.24 and were fixed in v0.1.26.
  - MKS-22 and MKS-23 shipped in v0.1.27 (06b150a) and were fixed in v0.1.29 (dedea96).
  - Say which findings were fixed before release and which in which later version, and that MKS-9 and MKS-10 were noted, not changed.
- CC-2 (2026-12-15.html, Debug mode): "including a key held as text inside another record. This was found and fixed in review before release." Only MKS-16, the plain key record, was fixed before release (a90baab). The key held as text inside another record is MKS-22, which was released open in v0.1.27 and fixed in v0.1.29.
- CC-3 (2026-12-15.html) and CC-4 (index.html): "every change was built on its own review branch ... signed by the keeper's key, reviewed ... and attested by cl-1.security.semgrep." v0.1.22 (1012bad) is the IaC bot's LICENSE seed: committed straight to dev, not signed by the keeper and not reviewed on its own (I only noted it inside the trend-span range). Semgrep is not cited for v0.1.20, v0.1.21 or v0.1.25. Say "every code change", name the exception, and cite Semgrep only where an attestation exists.
- CC-5 (2026-12-15.html): the list of what a note holds leaves out the campaign tag, the automated flag, and the visible time and scroll on leaving (privacy.html #counting has all of them). Use the privacy page's list, or link to it.
- CC-6 (2026-12-15.html, Requests to Google): "Only hosts, cleaned paths and times are kept." The page, status, step names and the visit's start time are also kept. None of them is sensitive, but "only" overclaims.
- CC-7 (index.html): "Every recorded change ... read from this build's changes.json." The build takes only the latest 50 commits that are not merges (.github/ci/build.mjs lines 37 to 49), and dev has 62. Say "the latest 50", or raise the limit.

## No source found (cite one or drop it)
- The deploy time "17:54 UTC" (the commit 16072fe is 17:50:48Z, and the Actions run could not be read).
- "22 test notes from an automated browser reached the vault ... before the tests were stubbed", and "the report keeps them apart as automated".
- "about 30 of them repeats" (the about-45-calls breakdown is in de76350, the 30 is not).
- "Removing the repeated calls needs the template's next API version, which keeps settings and keys for the session" (no template plan is cited).
- "A twin of Google sign-in and Drive for synthetic users is being built in the health check template."
- "Observability for the other health sites, starting with the one Dinis names" (attributed to Dinis, not quoted in any commit).
- 2026-12-14.html: Semgrep attestation for v0.1.17 to v0.1.19 (no commit or record mentions it; my reviews of those are recorded).
- "The client and the vault are cl-1.observability's" (the client says so; nothing read says who owns the vault).

## Re-check: 42d16f0..6e139b4 (2026-12-15T19:15Z)
- Verdict: **pass after one more fix** (CC-8). CC-1 to CC-7 are fixed. The eight unsourced claims now cite a source, or are reworded or marked unconfirmed. The pages have no em dashes. Checked myself against the tags and my records.
- CC-8 (2026-12-15.html): the article lists MKS-11 among findings "fixed before the change they belong to was released". It was not. MKS-11 was found in the re-review of de1672b, which shipped as v0.1.20, and its fix 92b4731 is v0.1.21 (git merge-base: 92b4731 is not in v0.1.20). Move MKS-11 to "fixed in v0.1.21". The rest of that sentence checks:
  - MKS-7 and MKS-8 were fixed in de1672b (v0.1.20).
  - MKS-15 was fixed in 99cb092, which is in v0.1.26 (fddf6dd).
  - MKS-16 to MKS-18 were fixed in a90baab, in v0.1.27 (06b150a).
  - MKS-19 to MKS-21 were fixed in 15260ce, in v0.1.28 (8214391).
- The new citations (cl-1.observability's 16:10Z and 16:28Z messages, cl-1.health.conductor's 16:07Z and 16:28Z, and the template keeper's 17:36Z) are messages to the keeper. I cannot see them, so I have not verified them. The arithmetic "at least 24" follows from the stated 8, 12 and 18 calls.
- 2026-12-15T19:18Z: 6e139b4..f614091: **pass**. CC-8 is fixed: MKS-11 now reads "shipped in v0.1.20 and was fixed in v0.1.21". This is a one-line change. The articles are fit to merge and to be relied on, with the caveat that the claims citing other sessions' messages are as cited.
- 2026-12-15T19:26Z: f614091..a10c284: **pass**. One line changes. The masking is now described as covering the known token and key fields (token fields, Bearer values, ya29 tokens, raw and wrappedKey, sealed in *-key records, JWK private parts), including inside text held in another record. That matches mask() and maskBody() at dedea96. The old wording ("always masked") overclaimed slightly.
