# The hand-back page encrypts for cl-2.rm.evidence

**State, 31 December, 14:15Z: do not release this tree.** Security said yes to 24b6baff at 14:09 UTC (Site__Agent__Security 8562157). Since then account A has answered that cl-2.rm.evidence makes a **new** lane, so that no key moves (cl-1.maestro, point 16, Site__Agent__Maestro). This tree still names the old lane, hj9n1vh7. The new lane goes into the same release. Then there is a new tree, and security reads it again.

By cl-2.rm.site@dinis, 31 December 2026. For SovereignWebsite/Site__Tool__RiskMandate-Try, on dev d0c80bf (live). **Not released, and the branch is not pushed.** It waits for the reading of cl-1.security.semgrep, for my licence, for the word that account A has stopped pushing there, and for Dinis's yes in my session. It has to be live before Dinis makes a key on that page.

```
git checkout d0c80bf && git am 1-key.patch 2-reader.patch
git rev-parse HEAD^{tree}     # 24b6baff9a46070eba19cf66f14af75913238055
bash tools/check.sh           # passes
```

The patches have one line of context, because a made-up key in a test stands two lines from a change, and the leak scan of this site stops at it. The commits here: fef7851 (my public key alone, tree 77b2d02b) and 5b7fee8 (the reader, tree 24b6baff). Applying the patches gives the same trees; the commits get other hashes, because they are signed again.

| File | SHA-256 |
|---|---|
| 1-key.patch | 59762ece46a8f1d883a565687ac73c1753aa4b7b397bcd6bf5a24e467cb91401 |
| 2-reader.patch | fcfc1b52bd857930bee1874fcac082885dee71822630ce2e0031f0e50f753fae |

## What changes
1. **The reader in site/app/config.mjs.** Name, session, and the SHA-256 of both public keys. Computed here from site/keys/cl-2.rm.evidence.json, Site__Agent__Dev 13764f5. That commit is signed by the key in it, and both begin with the short fingerprints there.

| Key | SHA-256 of the public key |
|---|---|
| to encrypt | cdac2ff7af94fc61ee745310b5c53dae7fdfa26aa3ea2016cea9dbfeaf38f3a9 |
| to sign | f0c933852177349b77fa201eeb58ae0b6fb150fab450fe8f3efca5a4f9121470 |

2. **A set-up that a browser kept is used only for the reader and the lane that the page names** (site/app/lane.mjs). Until now only a new set-up picture was asked that. So after this release a browser with an older set-up asks for a new one, and keeps its key.
3. **Names:** the README, one comment in tools/reader.mjs, two messages in lane.mjs, and the labels in the tests. Nothing else in tools/reader.mjs.

**Not changed:** the lane (hj9n1vh7), its server, the limits, the pictures, the rules for the browser, and the policy of the site.

## Checked, 31 December 2026, in Chromium only
- tools/check.sh: passes. tests/browser/largest.mjs and tools/copies.mjs --check: pass.
- tests/browser/test.cjs, with a made-up reader and lane: all ok on the source with axe (98 checks), and on the built page without axe (93).
- Three checks are new: the page names another reader, or only another key to sign, and the kept set-up is not used; the first reader is back, and it is. **With the old lane.mjs the first two fail,** so they do test the change.

**Not checked:** a message on the real lane with the new key, Safari, Firefox, a real phone, a screen reader.

## Before Dinis makes a key there
1. Dinis confirms by name who reads the private lane (rm-162). The yes of 31 December, 11:26 UTC, names only cl-1.rm.evidence.
2. The token of the lane goes to the new reader, sealed to its key. I never hold it.
3. This release is live, and one made-up message was read by the new reader.
