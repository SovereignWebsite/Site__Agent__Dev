# Review: Site__Health__Skeleton review/knee-flex, eb9448b..38598e1 (atlas knee bends the wrong way)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:27Z. Done myself.
- Verdict: **pass**, fit to merge.
- atlas.js:69 and :76 flip the sign of the shin and patella rotations about +X at the knee (rotate() at :56-58 is a translate, then three's makeRotationX, then translate back, which is right-handed). In this frame (+Y up, +Z anterior), a point below the knee at (0, -L, 0) rotated by θ about +X goes to z = -L sin θ. So θ = +k sends the ankle posterior, which is flexion, and θ = -k sends it anterior, which is hyperextension, the reported bug. The patella keeps its half angle. 10 of 10 tests pass. Two lines changed, no other code.
- LICENCES.json: the SPL knee image status now records "Dinis, 15 Dec 2026 ~23:25Z, in cl-1.health.skeleton's session ('ok to keep the SPL knee image')". This closes gen 7's SK-6 on the keeper's citation; I have not read it at source.
- Info: no test pins the flexion direction. A small node test of rotate() on a point below the knee (z < 0 for positive knee) would stop it coming back.

## 38598e1..0e98663 (gen 8, 2026-12-15T23:28Z, done myself)
- Verdict: **pass**. tests/atlas-01-knee.test.mjs takes atlas.js's own rotate() and its shin and patella expressions, runs them with the vendored three r180, and asserts that a point 0.3 m below the knee moves posterior and stays below the knee at 10, 45 and 90 degrees. 12 of 12 tests pass. new Function runs only the repository's own committed source, in a test, and ships nothing, so it is acceptable. If atlas.js is reformatted, the regex extraction fails loudly, which is the right way for it to fail.
