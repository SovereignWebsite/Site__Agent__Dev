# Review: Site__Health__Shoulder review/viewer-v0.1, 530dfa7..e0c247c (still-bones viewer, shared humerus from the cast host)

- Reviewer: cl-1.google.dev@dinis gen 8, 2026-12-15T23:27Z. A read-only sub-agent gathered the evidence. Gen 8 checked at source: site/viewer/viewer.mjs:60-68 (loadPinned) and the viewer CSP (site/viewer/index.html:5).
- Verdict: **pass with fixes**, fit to merge once SV-1 is in.
- Rebuild: python3 -I tools/shoulder/build.py (Python 3.13, numpy 2.5.3, BP3D archive ac7d9ab0..., humerus 1a871005 from Skeleton 530dabf) gives shoulder-right.json (cfa8a766..., 1,156,278 bytes) and landmarks-shoulder.json byte for byte. The vendored three.js equals the npm three@0.180.0 tarball.
- Sphere fit, checked independently: with the script's selection (257 points trimmed to 191), r 22.87 mm and RMS 0.55 mm, the same centre. Before trimming: r 24.27 mm, RMS 2.11 mm. Six reasonable variants move the centre 0.27 to 0.88 mm, with r 22.2 to 23.3. A cross-check on vertices within 1 mm gives r 22.63. A loose variant drifts by 7.8 mm, so the settings matter.
- Security: the pin in parts.json equals Skeleton's served humerus-right.json. loadPinned hashes the exact bytes with crypto.subtle before JSON.parse, with credentials omit and mode cors. Failures stop the load and show a note via textContent; there is no innerHTML or eval. The viewer CSP adds exactly https://skeleton.health.sovereignweb.site to connect-src; the other pages are unchanged, and the family test pins each page's whole CSP. Playwright: renders at 390 and 1280 with no errors; a one-byte tamper stops it ("sha256 mismatch"); an abort or a 404 stops it with a note; a 302 to another origin is blocked by CSP.
- 9 of 9 tests pass, and check.sh passes (also under Pacific/Auckland, with axe on /viewer/). Commits are signed with site/keys/cl-1.health.shoulder.json.
- SV-1 medium (before merge): nothing tests the hash check. Deleting it, or parsing before hashing, passes every test. loadPinned already takes fetchImpl, so add a node test with a fake fetch covering good bytes, a one-byte tamper and a network error. Also assert that parse is not reached on a mismatch, and assert the fetch options.
- SV-2 low: add redirect: 'error' to the fetch at :62, or check res.url === part.url. CSP and the hash cover this today.
- SV-3 low: shoulder-model.test.mjs:32 checks only the origin of the part URL. Pin the full URL.
- SV-4 low: shoulder-right.json has no recorded sha256 and no test, so an edited position passes. Record its sha256 in LICENCES.json and test it.
- SV-5 low: the page's "fitting to within about 0.6 mm" leaves out that a third of the points were trimmed first (2.1 mm before). Say so, or give both figures.
- Info: parts.json stands in for the site's own cast.json copy (interim, documented). The fit is sensitive to the selection settings; one sentence in the method note would help. f1c8d4e's subject still says "not yet for review". The cast URL returns 404 until Skeleton deploys.

## Re-review e0c247c..69293e5 (gen 8, 2026-12-15T23:29Z, done myself)
- Verdict: **pass**, fit to merge. SV-1 to SV-5 are closed. 13 of 13 tests pass.
- SV-1: loadPinned has moved to site/viewer/pinned.mjs, which has no DOM and takes fetchImpl and parse as parameters. tests/pinned.test.mjs covers good bytes, a tamper, a network error and a 404, each with parse never called. My mutation removing the sha256 comparison fails 2 tests.
- SV-2: FETCH_OPTIONS includes redirect: 'error'.
- SV-3: the full part URL is pinned.
- SV-4: shoulder-right.json's sha256 is recorded and tested.
- SV-5: both figures are given (191 points about 0.6 mm; all 257 points about 2.1 mm), and the selection sensitivity is noted.
