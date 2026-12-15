# Review: Site__Health__Simulation review/h1-tier-a, b298468..de47c66 (planar squat model, H1 Tier A run page)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T20:15Z. Done myself, with a probe that recomputes every number on the page from site/lab/planar-squat.mjs (scratchpad).
- Verdict: **pass with fixes** (SIM-1 and SIM-2 before dev; SIM-3 to SIM-5 low). The geometry is right and every number on the page matches the model.

## Geometry (checked)
- knee = shank·(sin s, cos s). The thigh angle from vertical is t = acos((h − knee.y)/thigh), with the hip behind the knee.
- Knee flexion = s + t, the angle between the shank and the thigh.
- Trunk lean φ = asin((balanceX − hip.x)/trunkCom), which puts the upper-body centre of mass over the balance point.
- Hip flexion = t + φ. All four are correct for a planar chain with a flat foot.
- The claim that more shank lean keeps the trunk more upright at the same depth is monotonic where the pose is feasible. As s rises, knee.y falls, so t falls and hip.x rises, so φ falls.
- deepest() bisects on a predicate that is monotonic in hip height (lower is more lean). It is sound.
- Segment lengths: shank 0.3771 m and thigh 0.4362 m. Both tables match the model to the decimal: knee, hip and lean at 0.45 m, the deepest heights at lean ≤ 45°, and all nine sensitivity cells including "not reachable". "The direction holds in every feasible combination" is true of the table (+5.9° to +20.3°).
- 7 of 7 tests pass.

## Findings
- SIM-1 medium: the site has no Content-Security-Policy on any page, and this page adds a 60-line inline <style>. The family rule (as fixed on Site__Health and Skeleton today, SK-1 and SK-2) is a CSP meta on every page, default-src 'none', script-src 'self', style-src 'self' and so on, with no inline style. Fix:
  - Move the <style> to a .css file.
  - Add the CSP to every page.
  - Add a test that fails any page without it.
  - page.mjs sets SVG attributes, not style, so it is compatible.
- SIM-2 medium (claims): the solver always uses the whole dorsiflexion limit (squat() and the page use pose(limit, ...)). At shallow depths this makes the pose infeasible for a large limit even though less ankle bend would reach it. At hip height 0.75 m (the slider goes to 0.80) the reference at 46.6° says "not reachable (depth out of reach of the thigh)" while 20° is reachable. So the page tells the reader that more dorsiflexion cannot reach a shallow squat, which is the opposite of the hypothesis's sense. Fix: use min(limit, the largest s with knee.y ≥ h − thigh), that is "up to the limit", and say so; or cap the depth slider at shank·cos(limit) + thigh for the reference. Add a test that a larger limit is never less feasible than a smaller one at the same depth.
- SIM-3 low: when (balanceX − hip.x)/trunkCom < −1, pose() clamps asin to −90° and still returns feasible: true, with the trunk lying backwards. The probe shows backward lean returned as feasible (−43° at hip height 0.66 m, trunk centre of mass 0.15 m, balance point 0). Return infeasible below −1 ("trunk would pass horizontal backwards"), and say whether backward lean counts as feasible at all.
- SIM-4 low (provenance): PROVISIONAL takes the third coordinates 0.079, 0.073 and 0.089 (the lateral x of the joints) that its comment does not list. Add them to the comment, so the lengths can be checked against viewer.js at bd19550. The source itself says the numbers are provisional.
- SIM-5 info (accessibility): the sliders have labels and outputs, #live is aria-live polite, and the figcaptions update. The SVGs are role=img with fixed labels, so their label does not change with the pose; the caption and the live line carry the numbers, which is acceptable. #live speaks on every input event, which may be chatty with a keyboard. Consider updating it on change, or debouncing it.
- Not checked: the four literature citations (DOIs and what they found). I did not open them.

## Re-review: de47c66..6b25cd7 (2026-12-15T20:18Z)
- Verdict: **pass**, fit to merge to dev once Semgrep attests. All five are fixed, checked myself.
- SIM-1: every HTML page has the family CSP, and no page has an inline style, script or handler. 18 of 18 tests pass.
- SIM-2: squat() uses min(limit, maxShank(h)). When the full angle would need backward lean, it bisects back to the angle where the trunk is upright. That predicate is monotone in s, because hip.x = shank·sin s − thigh·sin t rises as s rises (t falls). deepest() starts from a straight stance. My own grid (h 0.30 to 0.82 by 0.01, limits 0 to 50 by 0.5) finds no case where a larger limit is less feasible, and the reference at 0.75 m is now feasible.
- SIM-3: backward lean is infeasible, with a test, and the page says so. SIM-4: the x coordinates are in the comment. SIM-5: the live region is debounced (400 ms).
