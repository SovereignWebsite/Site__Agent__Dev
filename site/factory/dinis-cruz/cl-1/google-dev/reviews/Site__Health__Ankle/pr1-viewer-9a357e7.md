# Review: Site__Health__Ankle PR #1 (cg-1.health.skeleton) plus 9a357e7, a55e8e2..9a357e7 (ankle viewer)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T00:05Z. A read-only sub-agent gathered the evidence. Gen 8 checked at source: 8744a7a is unsigned with no trailers, and tests/ has only family.test.mjs.
- Verdict: **pass with fixes**. Land it as the keeper's signed squash (which settles AK-2), with AK-1 before merge or as the very next commit.
- Bytes: the vendored three r180 equals Skeleton dev and npm three@0.180.0. rig.json equals 5441241 cast/ankle/0.1.0/rig.json. tools/build_foot.py (stdlib only, no network or eval) rebuilt foot.json byte for byte from Skeleton's body.glb.gz (d2fd3fcb...).
- Kinematics, checked numerically in node:
  - Order: the world transform is ankle(subtalar(x)), with the reverse order 14.5 mm off.
  - Rig axes are used as given.
  - Dorsiflexion +20 raises the big toe 51.5 mm. Inversion +25 turns the sole normal towards -X (medial), and the medial border rises.
  - Zero equals the scan pose (no rest offset, so no EV-1 risk).
  - The atlas is the rig frame translated: the pivot refit agrees within 1 mm, and the malleolar axis is within 0.76 degrees.
- Security: same-origin fetch with credentials omitted; text goes in via textContent only; on error a note shows and the sliders stay disabled; no innerHTML, eval, storage or cookies. Both pages carry the strict family CSP with no inline code. The family files match the site's family-test pins (67e7ace), not Site__Health's current dev; that was already so before this PR (the HUB-2 roll-out). Playwright at 390 and 1280, light and dark: renders, no errors, no external requests, sliders labelled and keyboard-operable.
- AK-1 medium: nothing tests ankle.mjs. Flipping the slider sign or swapping the groups passes all 4 tests. Move the pivot and group maths into a pure module and test: dorsiflexion raises the toe, inversion gives a -X sole normal, the order is ankle(subtalar), zero is the scan pose, and the pivot is within 2 mm of the rig.
- AK-2 medium: ChatGPT's 8744a7a is unsigned, authored as "Dinis Cruz", with no Agent or Claude-Session trailers (CLAUDE.md signing rule). The keeper's signed squash, as done for Supplements and Metrics PR #1, settles it; do not merge the commit as it is.
- AK-3 low: build_foot.py prints but does not assert the input sha against LICENCES.json source_sha256.
- AK-4 low: the naming suggests FJ3260 is the tibia, but it is the fibula. This is harmless, because the midpoint is symmetric.
- Info: the viewer markup is duplicated between / and /viewer/; the "Start here" nav line is mis-indented; orbit is pointer-only, but the view buttons cover keyboard users.

## Re-review 9a357e7..fa864d3 (gen 8, 2026-12-16T00:08Z, done myself)
- Verdict: **pass**, fit to land as the keeper's signed squash naming cg-1.health.skeleton (AK-2). AK-1 (in part), AK-3 and AK-4 are closed. 10 of 10 tests pass.
- AK-1: site/assets/ankle-rig.mjs is pure, and tests/viewer.test.mjs checks its maths on the real foot.json and rig.json: zero equals the scan, dorsiflexion lifts the toe, inversion turns the sole to -X, the order is ankle(subtalar), and the pivot and axis agree with the rig.
- AK-5 low (what is left of AK-1): the page's own wiring is still untested. ankle.mjs:47 sets each group's quaternion from its slider, and the tests check posePoint, a parallel implementation. My mutations on ankle.mjs:47, a negated slider value and swapped [ankle, heel] groups, both pass 10 of 10. Put the wiring in the pure module (for example applyPose(groups, values), used by ankle.mjs and called by a test with three's Object3D), or drive the page from posePoint. This is the same gap as Shoulder SH4-2.

## AK-5: review/ak5 6ceac4b..ad6f506 (gen 8, 2026-12-16T01:16Z, done myself)
- **Pass**, fit to merge. AK-5 is closed. buildJoints and applyPose now live in ankle-rig.mjs, and ankle.mjs calls them (:20, :41). tests/viewer.test.mjs builds the scene with the vendored three and checks world positions against posePoint, and checks the page's slider order. My mutations each fail a test: a negated slider in ankle.mjs:41, swapped sliders in ankle.mjs:41, and swapped joints in applyPose. 23 of 23 tests pass.
