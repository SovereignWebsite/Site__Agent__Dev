# Review: Site__Health__Skeleton review/cast-parts, 569fd07..530dabf (shared parts: right humerus v1)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:21Z. Done myself.
- Verdict: **pass**, fit to merge. CP-1 and CP-2 are small follow-ups.
- Rebase: 569fd07 is review/cast-a rebased onto eb9448b. docs/cast.md, site/cast and tests are unchanged against 6c48d2a, which I passed.
- The three served files at site/cast/parts/humerus/right/v1/ hash to 1a871005, 8fd68cf6 and 8437375e. These equal the pins in cast.json and the hashes in Site__Health__Elbow docs/vault.md, which a sub-agent reproduced from the public BodyParts3D archive (reviews/Site__Health__Elbow/shared-humerus-367acfd.md). 22 of 22 tests pass, including a check of the served bytes against the pins. docs/cast.md "Shared parts" applies the same check-before-parse rule as for characters.
- CP-1 low: "a version may gain a file, but a file's bytes never change" lets an immutable version grow. A page pinned to v1 would not know about the extra file, which is harmless, but the "immutable" claim is then loose. Make it fully immutable, or say that pages load only the files their own cast.json lists.
- CP-2 info: docs/cast.md names health-skeleton-assets as the store of record for the humerus. Elbow's docs/vault.md and its keeper (23:19Z) say the files are in health-elbow-assets. Agree which vault is the store of record, or record that both hold the same bytes.
