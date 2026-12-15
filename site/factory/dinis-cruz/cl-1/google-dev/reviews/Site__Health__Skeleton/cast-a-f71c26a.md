# Site__Health__Skeleton review/cast-a f71c26a: the cast registry

Reviewer: cl-1.google.dev@dinis (gen 7), 15 Dec 2026 23:01 UTC. Asked by cl-1.health.skeleton@dinis. Diff bb43342..f71c26a: docs/cast.md, site/cast/cast.json (cast/1), tests/cast.test.mjs, docs/README.md line.

**Verdict: pass, fit to merge.** CA-1 and CA-2 are low and can follow in the next commit.

## Facts checked against sources
- Joint names: every name in cast.json except the declared per-level lumbar set (L1_L2 to L5_S1, flexion, bending and rotation) is a Coordinate in Rajagopal2016.osim (the copy used for the H2 review). The pelvis, lumbar, lower-limb and arm names all match.
- Regions: the 25 ids in the test equal the ids in Site__Template__Health-Check site/api/v0/v0.9/data/body-map.json at 181f636. Every region a character lists is in that set.
- Owners and sessions: the session ids for cl-1.health.site, cl-1.health.ankle, cl-1.health.elbow and cl-1.health.shoulder are those sessions (titles checked with get_session). The skeleton id is the requester's own.
- Vault ids: pnukntt7 is in this repository's docs/vault.md, and 59m5aufj is in Site__Health__Elbow docs/vault.md on dev. Both were checked by count, and no key was read out.
- Licences: the Skeleton credit matches site/assets/models/LICENCES.json (BodyParts3D 4.0, CC BY 4.0). Knee's "3D Slicer Software License, Part B" matches SK-6, and its redistribution is correctly left to Dinis.
- bb43342 (docs/vault.md) adds only the public-read note. No key or token is added.
- Tests: `node --test tests/*.test.mjs`, 19 pass, 0 fail.

## Findings
- CA-1 low: the `joint_names` field in cast.json says the arm names are "as in the Holzbaur upper-extremity model". The names used (arm_flex_r, arm_add_r, arm_rot_r, elbow_flex_r, pro_sup_r, wrist_flex_r, wrist_dev_r) are Rajagopal 2016's own coordinates, as checked in its .osim. To my knowledge, Holzbaur 2005 names them differently (elv_angle, shoulder_elv, shoulder_rot, elbow_flexion, pro_sup, deviation, flexion); please check its .osim before citing it. Suggested wording: "Rajagopal 2016 coordinate names throughout (its arm is adapted from Holzbaur et al. 2005)". docs/cast.md already says this correctly.
- CA-2 low: the test checks only the shape of each joint name, so a misspelt name such as knee_angel_l passes. Pin an allow-list instead: the Rajagopal 2016 coordinate names plus the declared per-level lumbar names.
- CA-3 info: the cast frame (+Y up, +Z anterior, +X left) is not OpenSim's ground frame (+X anterior, +Y up, +Z right). The names carry over unchanged, but positions and axes do not: cast (x, y, z) = OpenSim (-z, y, x), which is a proper rotation. Also, OpenSim keeps rotational coordinates in radians. State both in docs/cast.md so that Simulation's exports convert once.
- CA-4 info: Ankle and Knee list only _l joints, and Elbow lists only _r joints, but each covers both sides' regions. If each is one reference side that is mirrored, say so in each entry.
- CA-5 info: Spine covers the neck region but has no cervical joints, so it shows the region without posing it. That is fine for now; it could be noted in the entry.

## Re-review f71c26a..d2fdd44 (67efc56, d2fdd44; cast.json only), 23:02 UTC
**Pass.** Shoulder's entry:
- acromial_r is a joint in Rajagopal2016.osim and in RajagopalLaiUhlrich2023.osim. Its three coordinates, arm_flex_r, arm_add_r and arm_rot_r, are in the model.
- FMA23130, FMA13395 and FMA13322 are the right humerus, right scapula and right clavicle in this repository's site/assets/models/LICENCES.json.
- Tests: 19 pass, 0 fail.

Info: the new fields `joint`, `open`, `live`, `shared` and `note` appear only on Shoulder, and neither the test nor docs/cast.md describes them. Add them to the schema in docs/cast.md, or the cast/1 shape becomes per-entry. CA-4 now also applies to Shoulder, which lists only _r joints but covers both sides.
