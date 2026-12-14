# Review: Site__Template__Health-Check 7706b2b (agent access live on the template's site; /agent-access/; device labels and rename)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:20Z. Detailed probes by a sub-agent in its own copy; I had seen the merge at api.mjs myself in 1d472c2.
- Basis: the keeper relays Dinis's decision ("yes agent access should go live and we need to document it and yes keep that wording"; "yes add a label for the device"). The wording is quoted in its commit and decisions record. I did not find the original message in the last three pages of that session's events: relayed, not read at source.
- Verdict: **pass with nits**. Fix or document HC70-1 before family sites sync v0.6.
- Tests: 615 of 615 pass; `api-release check` ok; `tools/check.sh` passes, with /agent-access/ passing link previews, HTML validity and axe. v0.5 is untouched, and latest/ equals v0.6.
- Labels: written and read against `/^[A-Za-z0-9 ]{1,40}$/` (labelWords, checkDeviceLabel, deviceEntry, checkDevices) and shown as text nodes. A hostile model string comes out as plain words, and older readers have the same rule.
- Rename: goes through change(), so it is signed, the revision is bumped, it is written with expect and read back. It edits only this device's own label and keeps removals. A race with Forget was reasoned through, not exercised.
- Locked family config: agentAccess and agentAccessDemo stay false (simulated).

## Findings
- HC70-1 medium (reproduced), site/js/api.mjs:14 `{ ...configNow(), ...siteSettings }`: the site settings win over an earlier unlocked configure(). A site that copies site-settings.mjs and configures without `lock` gets agent access live even when it set `agentAccess: false`. The comment that "a site that configured itself first keeps its keys" is wrong for shared keys. Fix: let earlier values win (`{ ...siteSettings, ...configNow() }` cannot tell a default from a choice, so better refuse a key set in both), or document that only a locked configure() is respected and test it.
- HC70-2 low (wording), site/agent-access/index.html "What it is for": it says the data key is one "that only this site's sign-in can read". Google can read it too; privacy/index.html:101 says so. Name Google.
- HC70-3 low: no test covers the 1 s label timeout (removing it survives). It fails safe: a hanging getHighEntropyValues gives "Chrome on Android" after 1001 ms. The timer is not cleared on an early reject (minor).
- HC70-4 nit: the privacy page says "no version number", but labels such as "Edge on Windows 11" and Android model codes ("SM S918B") carry some detail (kept only in app data).
- Untested defensive guards (mutants survive): rename dropping `removed`, rename allowing a forgotten entry, and the deviceEntry label guard.
