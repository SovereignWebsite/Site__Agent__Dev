# Review: Site__Health__Simulation review/h2-tier-a, e4d7591..16cf819 (forward bend with reduced lumbar flexion, Rajagopal 2016 body)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T20:30Z. A read-only sub-agent gathered the evidence: Rajagopal2016.osim fetched from opensim-models d9b05d4, an independent recompute, scans and mutations in a scratch copy. I checked two findings at source:
  - H2-1: at hip 120°, lumbar 0, wrist height rises with knee flexion, 0.206, 0.292, 0.353, 0.388 and 0.396 m for knee 0 to 80°.
  - H2-4: the back moment at 0.10 m goes from 82.48 to 96.15 N m, +13.67 (+16.6%).
- Verdict: **pass with fixes** (H2-1 to H2-4 before dev). The model numbers, the hip and back moments and every table value are right, and the result stands.

## Findings
- H2-1 medium (forward-bend.mjs, knee branch of bend()): the knee branch can never succeed. With the hip at its 120° limit, flexing the knee rotates the trunk backwards (trunk = ankle − knee + hip + lumbar), so the wrists rise rather than fall. A scan over lumbar 0 to 60 and balance points −0.04 to 0.12 m finds no knee angle that lowers the wrists, so the "Knee flexion" column is always 0.0 and no test reaches that branch.
  - The "not reachable" verdicts are still true: a free 1° grid over hip and knee cannot reach 0.10 m at L=0 or L=15.
  - Fix: remove the branch, or replace it with a rule that works (for example, knee flexion with the trunk angle held). Reword the page where it says the knees bend at the hip limit.
- H2-2 medium (forward-bend.mjs:92): the comment "positive: pulls forward into flexion" is wrong for the knee. Weight in front of the knee is an external extension moment there. The knee values (+79 to +109 N m on the page's poses) are exported but not shown. Fix: give the sign for each joint, or negate the knee value.
- H2-3 medium (tests): the hand check runs only at upright, where every rotation is the identity, so geometry and membership faults pass. In mutations, flipping every sign is caught. Six are not (8 of 8 pass):
  - dropping the pelvis from the hip moment (11.8 kg)
  - counting the tibia in the knee moment
  - rotating the femur centre of mass the wrong way
  - the shoulder or the torso centre of mass ignoring lumbar flexion
  - moving the patella
  - Fix: add a hand-checked bent pose. The sub-agent's independent forward kinematics at bend(30, 0.30), with g = 9.80665, gives back 110.82 and hip 164.76 N m, against the module's 110.86 and 164.82; the gap is the g value. Add a test of which segments each joint's moment includes.
- H2-4 low (index.html:69): "It changes by only a few percent" is false at 0.10 m, where it is +16.6%. The change is +13.7 N m unrounded, not +13.6 (the page subtracted the rounded values). The other two (−2.3, +3.2) are right. "Inconclusive" still stands, because the sign changes with height. Write "+13.7 N m (17%)".
- H2-5 low: the page never states the moment convention. The hip value is both hips together, so say "external flexion moment, both sides". The tables use "-" and the text uses "−".
- H2-6 low (rajagopal2016-planar.mjs:8-14): the MIT notice is cut after "EXPRESS OR IMPLIED". The licence asks for the whole notice, so paste it in full. The copyright line matches the source.
- H2-7 info (firstCrossing): it is correct. It finds the first upward crossing and returns null when there is none. Near upright the wrist rises by at most 2.0 mm over the first ~6° and is smooth after that, so a 1° step cannot miss a crossing. Number.isNaN(fa) on line 104 is dead code. A NaN at the start of a bracket falls through to 1° accuracy, but that never happens in the slider ranges.
- H2-8 info: the oblique ankle axis (11.7°) is taken as a pin, which changes the sagittal tilt by about 2%. g is 9.81 where the model uses 9.80665.
- H2-9 info: the suite is 27 tests (8 + 10 + 9 CSP), not 26. Run it as node --test tests/*.test.mjs.

## Checked and correct
- Every number in rajagopal2016-planar.mjs matches the .osim:
  - joint offsets for the hip, walker knee, ankle, subtalar, MTP, back, acromial, elbow, radioulnar and hand frames
  - all masses and centres of mass, with a total of 75.337 kg
  - the hip, knee and ankle ranges
- The sagittal projection (x and y kept, z dropped) and its signs are right, and all frames are aligned at zero.
- The pin knee is exact at knee 0, which is every published result here.
- Moment membership is right: back is torso plus arms, hip adds the pelvis, knee adds the femur and patella, ankle adds the tibia. The ankle moment is constant (28.1 N m) by construction.
- All four tables reproduce exactly, "not reachable" rows included. "+24°, about 20 N m (14%)" is right (24.01°, 20.27 N m, 14.0%). The directions hold over 9 heights × 7 balance points.
- The page has the family CSP and no inline code. The sliders are labelled, the live summary is debounced, and there are no em dashes. Optionally, point the SVGs at their dynamic figcaption with aria-labelledby.
- Not checked: the literature, check.sh, and rendering in a browser.

## Re-review: 16cf819..a6a4a56 (2026-12-15T20:33Z)
- Verdict: **pass**, fit to merge to dev once Semgrep attests. Checked myself.
- H2-1: the knee branch is removed. The rule keeps the knees straight and says why, and the page is reworded.
- H2-2: only the back and hip moments are reported, defined as external flexion moments (both hips together).
- H2-3: the bent-pose and membership tests catch faults now. Two mutations I ran in a scratch copy fail 2 tests each: moving the pelvis into the upper-body level, and rotating the femur centre of mass the wrong way.
- H2-4: the page now says +13.7 N m, and "only a few percent" is gone.
- H2-6: the full MIT notice is there, including the warranty and liability paragraph. H2-5, H2-7, H2-8 (g is 9.80665) and H2-9 are done.
- 28 of 28 tests pass.
