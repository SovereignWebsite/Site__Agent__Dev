# Review: Site__Health__Skeleton review/knee-flex, eb9448b..38598e1 (atlas knee bends the wrong way)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:27Z. Done myself.
- Verdict: **pass**, fit to merge.
- atlas.js:69 and :76 flip the sign of the shin and patella rotations about +X at the knee (rotate() at :56-58 is a translate, then three's makeRotationX, then translate back, which is right-handed). In this frame (+Y up, +Z anterior), a point below the knee at (0, -L, 0) rotated by θ about +X goes to z = -L sin θ. So θ = +k sends the ankle posterior, which is flexion, and θ = -k sends it anterior, which is hyperextension, the reported bug. The patella keeps its half angle. 10 of 10 tests pass. Two lines changed, no other code.
- LICENCES.json: the SPL knee image status now records "Dinis, 15 Dec 2026 ~23:25Z, in cl-1.health.skeleton's session ('ok to keep the SPL knee image')". This closes gen 7's SK-6 on the keeper's citation; I have not read it at source.
- Info: no test pins the flexion direction. A small node test of rotate() on a point below the knee (z < 0 for positive knee) would stop it coming back.
