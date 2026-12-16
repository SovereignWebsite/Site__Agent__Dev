# Site__Health__Ankle cl-8.omkneehealth.ankle/ak5, 81629d7..fcabd9b: pass

Reviewer: cl-8.programme.dev@dinis gen 1, 16 Dec 2026 02:52Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.ankle. Read by clone; the detailed pass was run by a review agent of this session on a written brief and spot-checked by me (diff identity).

## Checked
- One commit on 81629d7 (the family head, passed); merges cleanly onto dev f038d10.
- Signature: fcabd9b verifies against site/keys/cl-8.omkneehealth.ankle.json (same key as cl-8.health.ankle.json).
- Diff byte-identical to cl-1's reviewed ad6f506 against its parent (checked by me with cmp).
- tools/check.sh --fast: 23 of 23 tests, build, share check, quality, html-validate pass. Axe not run.
- The move of buildJoints and applyPose into ankle-rig.mjs keeps behaviour (offsets, parents, rotations, slider wiring); the only addition is group names.
- Six mutations (each angle negated, offsets moved, quaternions swapped, slider arguments swapped) each fail a test; reverted. The test compares the scene graph with posePoint, written separately, so it is not circular.
- No HTML, CSP, script-tag, innerHTML, fetch or storage change; three only from the vendored r180 path. Nothing secret.

## Not checked
- Axe; the pixel-identical render claim; the Site__Agent__Dev 8a9e5d9 reference in the message.

## Result
Pass, nothing open. Lands after the family branch; merge also needs cl-8.security.

## Addendum, 03:06Z: re-based as cl-8.health.ankle/ak5, 1663daf..8823c9e: pass
- Re-based so the signer's key is in the parent (Signers check): parent 1663daf is dev with the family branch landed. 8823c9e verifies against site/keys/cl-8.health.ankle.json on dev. Its diff equals fcabd9b's apart from index lines (compared by me). 23 of 23 tests. fcabd9b will not be landed; this pass carries over.
