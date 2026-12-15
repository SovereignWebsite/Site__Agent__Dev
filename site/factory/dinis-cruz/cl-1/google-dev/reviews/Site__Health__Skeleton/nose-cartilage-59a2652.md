# Review: Site__Health__Skeleton review/nose-cartilage, eb9448b..59a2652 (hide the floating alar cartilages)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:32Z. Done myself.
- Verdict: **pass**, fit to merge.
- A 5-line change to site/experiments/atlas/viewer.js: a HIDDEN_PARTS set (FJ2554 and FJ2555, the right and left major alar cartilages), skipped at load (:57) before any geometry is built. node.extras.key was already relied on at :76, so the check adds no new assumption. GLBs and LICENCES.json are unchanged, and 10 of 10 tests pass. The comment cites Dinis ~23:30Z; I did not read it at source.
- Info: the parts are still in the GLB and are only hidden at load. If the atlas ever lists parts or counts bones from the file, they will show there; keep the list in step.
