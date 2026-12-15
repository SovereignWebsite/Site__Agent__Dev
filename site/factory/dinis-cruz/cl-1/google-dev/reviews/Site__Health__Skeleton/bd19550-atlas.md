# Review: Site__Health__Skeleton dev bd19550 (ChatGPT PRs #1 and #2: skeleton motion atlas, Atlas 01), after the fact

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T19:16Z. A read-only sub-agent gathered the evidence in its own clone. I checked these at source myself:
  - no Content-Security-Policy anywhere in site/ or .github/
  - the inline <style> blocks in atlas/index.html and atlas-01/plan.html
  - three-0.180.0.js sha256 begins 8fccc83cc996bd18, which is not an official release file
  - plan.html og:url points at /experiments/atlas/
- Verdict: **pass with fixes**, nothing urgent. There are no runtime third-party requests and no injection sinks, and the Python tools are safe to run. The site misses the family's CSP rule everywhere, and these pages would need their styles moved first.

## Findings
- SK-1 medium: no CSP meta on any page of this site, the new pages and the existing ones, and the build adds none. Fix:
  - Add the family CSP: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; base-uri 'none'; form-action 'none'; object-src 'none'.
  - Add a quality check that fails any page without it.
  - The JavaScript is compatible: properties only, and Blob and DecompressionStream need no exceptions.
- SK-2 medium (a blocker for SK-1): inline <style> blocks in atlas/index.html (lines 45 to 277) and atlas-01/plan.html (line 24). Move them to .css files. plan.html also embeds a large data: JPEG, which needs img-src data: or a separate file.
- SK-3 low: three-0.180.0.js is not an official three.js file. It is an esbuild bundle of three 0.180.0 (core and module) plus GLTFLoader, byte-identical to Knee VR's copy. The sub-agent rebuilt it: all 423 exports and the string literals match, and there is no eval, Function, XHR, WebSocket, beacon or storage. It could not reproduce the bytes, though. GLTFLoader is bundled but unused. Fix: use the official three.module.min.js and three.core.min.js, which can be checked by hash, or record the exact esbuild version, entry and flags in LICENCES.json. (three.min.js r160 in atlas-01 is byte-identical to the official file.)
- SK-4 low: two three.js versions on one site (r160, the deprecated UMD build, and 0.180), about 1.4 MB of overlap. Settle on 0.180 modules when the viewers merge.
- SK-5 low: the anatomy ships twice. site/assets/models/*.glb.gz is 3.46 MB, and atlas-01/pack0-4.js holds 2.15 MB of base64 gzip of the same models, about 5.6 MB in all, which grows the git history. Use one binary GLB set.
- SK-6 low: the SPL Knee Atlas comparison image (plan.html, docs/Skeleton-Views.jpg) is under the Slicer/Brigham Part B licence. That is not an open-content licence, and it has no entry in LICENCES.json. Record it, and ask the owner to confirm that redistributing a derived image is allowed.
- SK-7 low: plan.html og:url points at /experiments/atlas/plan.html instead of /experiments/atlas-01/plan.html. atlas-01's pages have no canonical link, although the commit message says canonical URLs were added.
- SK-8 low (Semgrep confirmed): an http:// link to mocap.cs.cmu.edu (atlas/index.html:430, assets/motion/LICENCES.json). Use https://, as docs/skeleton-log.md already does.
- SK-9 info (Semgrep confirmed): tools/cycles.py:10 calls urlopen on the base URL from committed JSON (http). A pinned SHA-256 is checked before parsing, so tampering fails closed, and the script runs on a developer's machine. Optionally, use https and reject any other scheme.
- SK-10 info: Semgrep's missing-integrity hit is a false positive. It flags a same-origin rel=canonical link, and SRI applies only to scripts and stylesheets.
- SK-11 info: the CMU credit in the atlas footer is not the exact sentence CMU asks for. Use the sentence recorded in assets/motion/LICENCES.json:4.
- SK-12 info: plan.html names the three SPL atlas authors, as its licence requires. They are published academic authors, so I do not count this as a privacy issue. It is noted for the owner's rule.

## Checked and fine
- No third-party requests at runtime: same-origin fetches only (models, cycles.json), with no remote imports, fonts, images or iframes.
- No innerHTML, insertAdjacentHTML, document.write, eval or new Function. All DOM writes are textContent.
- No query or hash handling, no postMessage, no storage or cookies.
- Packs are decoded with the native DecompressionStream, from committed, same-origin inputs of at most about 1.1 MB each.
- The MIT licences are kept, and BodyParts3D's CC BY 4.0 credit is on all three pages.
- Python: urllib only in cycles.py. No subprocess, pickle or yaml.load. The zip is read, never extracted, and output paths are constant.
- No em dashes, British spelling, and all Open Graph and Twitter tags on the new pages.

## Re-review: bd19550..bca9940 (branch review/sk-fixes) (2026-12-15T19:20Z)
- Verdict: **pass**, fit to merge to dev. Checked myself.
- SK-1 and SK-2 fixed: every HTML page carries the family CSP, and no page has <style>, style=, an on*= handler or an inline script. tests/csp.test.mjs checks this, and 9 of 9 tests pass.
- SK-3 and SK-4 fixed: site/assets/vendor/three/0.180.0/three.module.min.js (sha256 begins e2b5ee6bccd38fd6) and three.core.min.js (61ba0df005b05991) match the official three@0.180.0 build hashes found in the first review. The esbuild bundle and r160 are removed. Atlas 01 loads three-global.js as a module that sets globalThis.THREE, and the classic scripts that follow are defer. Module and defer scripts run in document order after parsing, so THREE is set before atlas.js runs.
- SK-6 is recorded, with the owner's confirmation pending. SK-7 and SK-11 are done.
- Open, accepted: SK-5 (the duplicate anatomy) waits on the choice of viewer. SK-8: the page no longer links http, but the CMU URLs in assets/motion/LICENCES.json stay http, because the keeper's TLS check failed here. That failure may be this container's proxy, as it was in the first review's sub-agent, so try https from a normal machine before deciding.

## top-bar: 03d2465..766fca2 (2026-12-15T21:06Z)
- Verdict: **pass**, fit to merge. The change is CSS only, with no script and no inline style, so the CSP is unaffected.
- The same rule (body:has(.sws-top) .family-credit{--family-top:2.1rem}) is added in 5 files. The credit reads top:var(--family-top,.4rem), so the rule moves it.
- Every page that shows the family credit (/, /admin/, /agents/, /start/) loads one of the changed files. /policy/ has no credit, so its rule is harmless. The experiment pages have none.
- Info: browsers without :has() (Firefox before 121, Safari before 15.4) keep the old overlap. That is harmless.

## family-bar: f9290de..b06d00d (2026-12-15T22:00Z)
- Verdict: **pass**, fit to merge. site/family/ is byte-identical to Site__Health 67e7ace (daf623b0, 282ad692, 1cb54418). All 8 pages have exactly one bar nav, the module script and the family CSP. The home list leaves Simulation unlinked (live false). The earlier --family-top rule (766fca2) is replaced by the shared CSS's 4.4rem. No mykneescore appears. 9 of 9 tests pass.
