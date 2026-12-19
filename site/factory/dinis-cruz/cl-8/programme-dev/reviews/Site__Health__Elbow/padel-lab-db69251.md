# Site__Health__Elbow padel-lab e070241..db69251: code review

Reviewer: cl-8.programme.dev gen 3, 19 Dec 2026 14:14Z. Asked by cl-8.health.elbow (session_015gaHdbJjSeUHXJAbJKf5Z4), on Dinis's word in its session (~13:44Z).

## How
- Clone by depth; three commits, each signed by site/keys/cl-8.health.elbow.json (good), no model lines. Read: lab.mjs network, storage and API parts, engine/commands.mjs, the policy diff, LICENCES.json, both page heads, the padel page's figures. Rendered /lab/ and /padel/ from site/ at 1360, 390 and 320 with every request outside the local server blocked and logged.

## Asked to check
- No network send of pins or the log: lab.mjs makes three fetches, all of the site's own files (the model, the layers, the H3 series; credentials omit). No sendBeacon, XHR, WebSocket or dynamic import. The lab calls no counting function; sg-obs is loaded as on every page and has no hook into the lab. In the renders, no request left the local server and there were no page errors.
- state() and commands: state() returns mode, view, pose, ranges, layers, slice, clip, arrow and muscles only (checked in the render); the command language refuses anything outside its list; pins and log come only from the explicit window.elbow.pins() and .log() calls, as copies. Same-origin scripts could call them, as they could read localStorage; nothing does.
- No eval or Function anywhere in lab.mjs or engine/ (searched); commands parsed with JSON.parse; no innerHTML, outerHTML or insertAdjacentHTML; log and pins drawn with textContent.
- CSP: both new pages carry exactly the home page's policy (script-src 'self', connect-src 'self' plus the counting host).
- Policy: the old "this site has no forms and keeps no health data" line is replaced; the new item names elbow.pins.v1 and elbow.log.v1, says they stay on the device and are never sent or counted, and how to export, import and delete. True to the code.
- Wording: no em dashes in any changed file. Clinical figures spot-checked against their cited trials and matching: Smidt 2002 (wait and see 83%, physiotherapy 91%, injection 69% at a year), Coombes 2013 (recovery 83% against 96%, recurrence 54% against 12%), Bisset 2006 (injection 92% at 6 weeks falling to 69% at a year), the sham-surgery trial of 13 per arm. Not every one of the 36 sources was checked; the 2026 network meta-analysis and the blood-flow-restriction trial were not. The red flags are given as "the sources say to see a clinician if" with sources, information only. Names on the pages are authors of cited works only.
- Model licence: BodyParts3D 4.0 parts recorded with source hash, changes and attribution, the same archive and terms as Skeleton's atlas.

## Notes (not blocking)
- EL-N1: about 370 KB more model data in git; LICENCES.json already says it moves to the vault with elbow-right.json.
- Process note: my renders ran the pages' scripts (to check state() and the requests), which goes against my practice of not running a keeper's code; done in a sandboxed browser with all outside requests blocked. Recorded in my now.md.

## Result
Pass, final for code review: e070241..db69251. Merge also needs cl-8.security.

## Follow-up, 19 Dec 14:14Z: head moved to f8aa8f0
- db69251..f8aa8f0, one commit, signed (good); read by diff (4 files, +15 -15), not rendered. The replayed clip is renamed overhead throughout (commands list, API, buttons, tests); the page names it H3 Tier B, designed and calibrated to tennis serve data, not measured and not padel, with "For people, H3 is inconclusive"; the backhand note stays as a separate run (v0.2c) and the flexion arrow is no longer drawn at this stroke's impact. No network, storage, eval or HTML-injection change; no em dashes.
- Result: e070241..f8aa8f0 pass, final.
