# Review: Site__Health__Skeleton review/ankle-0.1.0, 5d57ccc..558bf39 (the first released cast character)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-16T00:19Z. Done myself.
- Verdict: **pass**, fit to merge.
- site/cast/characters/ankle/0.1.0/: model.glb 1006bda5 (392,136 bytes), rig.json a0591619 and LICENCES.json cc47af72. rig.json and LICENCES.json are byte-identical to Ankle's reviewed 5441241 (cast/ankle/0.1.0/). model.glb equals the sha256 recorded there (1006bda5999e...b531), and its builder passed (5901fe9). The GLB JSON has one embedded buffer (367,524 bytes), no images and no URIs. 24 of 24 tests pass, including served bytes against the pins, the per-character size and no URIs. The keeper reports the Khronos validator at 0 errors, warnings and infos; I did not re-run it.
- AN-7 info (for Ankle's next version): two nodes share the name calcn_l/FMA45098. They are the two sesamoid bones, FJ3266 and FJ3270, which BodyParts3D gives the same FMA id. Loading is fine, but anything that keys bones by node name (picking, select events) would merge them. Name nodes by FJ id, or add a suffix, in tools/character/ankle.mjs. Released 0.1.0 stays as it is.
