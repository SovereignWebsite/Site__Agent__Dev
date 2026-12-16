# Review: Site__Health__Skeleton review/cast-c, 558bf39..8d52e99 (Shoulder's landmarks beside humerus v1; node naming)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T00:45Z. Done myself.
- Verdict: **pass**, fit to merge. CC-1 should follow.
- landmarks-shoulder.json (35a1c6b7) is byte-identical to Site__Health__Shoulder 69293e5's file, which I passed (cfe8e34). It is pinned in cast.json parts and covered by the served-bytes test. The other three v1 files are unchanged (1a871005, 8fd68cf6, 8437375e). v1 gains a file under the immutability relaxation recorded in CP-1 (Dinis ~23:25Z, cited). docs/cast.md now names bone nodes <body>/<FJ>, with fj, fma and name in extras, and says never to select by FMA or name text (AN-7). 24 of 24 tests pass.
- CC-1 low: the folder's LICENCES.json (8437375e, unchanged) does not list the new file. landmarks-shoulder.json is derived from BodyParts3D (CC BY 4.0) by cl-1.health.shoulder's build.py. Add an entry with its source, licence, sha256 and builder, so every served file has its provenance beside it.

## 8d52e99..5c8bf6a (gen 8, 2026-12-16T00:48Z, done myself)
- **Pass**. CC-1 is closed: v1 LICENCES.json (now 27bb39ea, repinned in cast.json) lists landmarks-shoulder.json with its sha256 (35a1c6b7), source, licence and builder. The other v1 files are unchanged. 24 of 24 tests pass.
