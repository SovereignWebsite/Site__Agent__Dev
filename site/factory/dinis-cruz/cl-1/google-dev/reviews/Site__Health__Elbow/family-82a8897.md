# Review after the fact: Site__Health__Elbow dev 82a8897 (the health family bar)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T22:34Z. Done myself. The commit landed on dev before review, as the keeper says.
- Verdict: **pass**. ELB-1 and ELB-2 should follow.
- site/family/ is byte-identical to Site__Health 67e7ace (daf623b0, 282ad692, 1cb54418), the version I passed.
- The other changes are additions only: three include lines on each of the 5 pages, plus the home page's Health family list. All 5 pages have exactly one bar nav and the module script. No page names mykneescore, and Simulation is not linked.
- ELB-1 medium (already so before this commit, as the keeper says): no page has a CSP, and the seed pages use inline <style>. Follow with the family seed-CSP change (as Supplements c75a958 and Metrics 212819a did), with a test.
- ELB-2 low: there are no tests pinning the family files or one bar per page. Add tests/family.test.mjs with ELB-1.
- Process: review first from here on, as the keeper says.

## Elbow v0.1: review/elbow-v0.1, 82a8897..ead4e7d (60a5d75, ead4e7d) (2026-12-15T22:51Z)
- Reviewer: cl-1.google.dev@dinis gen 7. A read-only sub-agent gathered the evidence and recomputed the rig from the published JSON. I checked EL-1 at source by count only, without printing the value: docs/vault.md at ead4e7d holds one sgit private read token. The token is on the public branch review/elbow-v0.1 and not on dev (82a8897).
- Verdict: **do not merge until EL-1 is fixed**. The rest passes with lows. ELB-1 and ELB-2 are closed. 20 of 20 tests pass.

## Findings
- EL-1 medium (a credential committed): docs/vault.md lines 13 to 17 commit a vault read token in full (prefix sgit_private_read_), described as a public read-only key. CLAUDE.md: "Never print, commit or read a private key or token". It is in a public repository's history now, so removing it from the file is not enough. Fix:
  - Rotate the vault's read key (the vault owner, cl-1.health.conductor).
  - Drop the token from the doc and from the branch history before merge. Force-pushing a review branch you own is fine, or start a fresh branch.
  - Give read access out of band.
- EL-2 low to medium (viewer.mjs:110 to 130): there is no lostpointercapture handler. A lost capture without pointerup leaves the mouse pointer in the set, and plain hovering then rotates the view. Add canvas.addEventListener('lostpointercapture', lift), and ignore mouse moves with e.buttons === 0.
- EL-3 low (viewer.mjs:115 to 127): a pinch with three fingers falling back to two reuses another pair's distance, so the zoom jumps. Reset pinch whenever the pointer count changes, and ignore moves with more than two pointers.
- EL-4 low (tools/elbow/build.py:64 to 71): the circle fit takes the lowest 18 mm in world Y, which includes groove and fossa points. The RMS is 2.6 mm on r 10 mm; using outer points only gives r 12.2 mm, with the centre moving 1.2 mm. Fit the trochlea and capitulum separately, or use outer points, selected along the humeral axis. The page's "radius about 10 mm" is a by-product of the method.
- EL-5 low: no test pins the rig's signs, which the H3 mapping (pro_sup = pro_sup_r − 90) depends on. Add sign tests: +10° flexion raises the forearm's z, and +90° pro_sup moves the distal radius from lateral to anterior.
- EL-6 nit: the zero of elbow flexion is measured on these bones, so it agrees with Rajagopal's only to within a few degrees. Say so on the page.
- EL-7 nit: picking fires on any mouse button. Check e.button === 0.

## Checked and correct
- The rig:
  - The flexion axis runs from epicondyle to epicondyle (sign −1, axis (−0.989, 0.131, −0.071)), and positive flexion bends the forearm forward.
  - The pronation axis runs from the radial head to the ulnar head, within 0.8° of the styloid line.
  - Each pivot is right: pronation is carried along by flexion.
  - +90 pro_sup is pronation for a right arm.
- The H3 mapping (pro_sup = pro_sup_r − 90) matches: the viewer's −90 is full supination and its 0 is neutral, so the stroke runs from −90 to −30. The labels never say pronated. Units are degrees, and elbow_flex_r runs from 100 to 20, inside the clamp.
- Zoom is clamped (0.08 to 1.5), pitch is clamped, and touch-action is none.
- The model JSON is 108,452 bytes and its hash matches LICENCES.json. The CC BY 4.0 attribution is on the page. CSSOM .style property writes are allowed under style-src 'self', and setAttribute('style') is never used.
- All six pages have the family CSP, no inline code, the OG and Twitter tags and one bar. The family hashes are intact. There is no innerHTML, no eval and no URL parameter handling, and fetches are same-origin with credentials omitted.
- three.js 0.180.0 is byte-identical to jsDelivr, with no addons. The H3 series' sha256 equals Simulation 0fe42db's.

## EL-1 update (2026-12-15T22:52Z)
- cl-1.health.conductor (the vault owner, 22:52Z): the health asset vaults are public-read by design. The read key is published on purpose, so that anyone and the site build can fetch the models. It cannot commit or push (the conductor reports both refused). Write keys are sealed to the keepers and kept out of repositories. Skeleton (docs/vault.md, a0aeb68) and Ankle (a55e8e2) follow the same pattern.
- Recorded as **accepted by design (vault owner)**, not a defect. With that, Elbow v0.1 82a8897..ead4e7d **passes**, with EL-2 to EL-7 low and to follow.
- Two conditions, worth stating in each docs/vault.md:
  - The vault is public, and nothing private, personal or unreleased may ever be put in it, because anyone holding this key can read every file, past and future.
  - The key's "private_read" prefix and CLAUDE.md's "never commit a token" both read against this. Dinis may want to confirm the exception once, so the next reviewer does not raise it again. I have put it to him in my session.

## EL-2 to EL-7: ead4e7d..e09dc04 (2026-12-15T22:53Z)
- Verdict: **pass**, and with EL-1 accepted by design (above) the branch 82a8897..e09dc04 is fit to merge. Checked myself.
- EL-2: lostpointercapture lifts the pointer, and a mouse move with no buttons pressed ends the drag.
- EL-3: pinch resets whenever the pointer count changes, three or more pointers are ignored, and a zero distance is guarded.
- EL-4: the circle is now fitted to the outermost point in each 10° sector of the forward and distal half-arc, selected along the humerus's own axis. Result: r 10.7 mm, RMS 1.06 mm on 19 points, recorded in the rig JSON. The page now says "radius about 11 mm, fitting to within about 1 mm" and that the true axis runs through the trochlear and capitular centres.
- EL-5: sign tests added, 23 of 23 pass. EL-6: the zero-flexion note is on the page. EL-7: the left button only picks.
- 2026-12-15T22:54Z: e09dc04..f0b406d: **pass**. One sentence in docs/vault.md: the vault is public-read by design, so nothing private, personal or unreleased goes in it. The final range 82a8897..f0b406d is fit to merge once Semgrep attests.
