# Review: Site__Health__Skeleton conductor/chatgpt-prs-3-8, b06d00d..7908ae4 (ChatGPT PRs #3 to #8 plus the conductor's changes)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T22:43Z. A read-only sub-agent reviewed b06d00d..ecf1777. I read 7908ae4 (docs/vault-pending.md, docs only, no key or secret) myself and checked SK3-1 at source: preview.js at 7908ae4 has a Simulation entry building links to its runs/ pages, while family.json marks Simulation live false.
- Verdict: **pass with fixes**. SK3-1 should be fixed before merging; the rest are low or info.

## Findings
- SK3-1 medium: the family review page links to Simulation, which is not live. site/experiments/family/preview.js:6 builds links to simulation.health.sovereignweb.site/runs/ and /runs/h1-tier-a/, and the footer links its start/. family.json says Simulation is live false ("no page links a dead address"), and the host does not answer. Follow family.json live: show it as unlinked text until it serves HTTPS.
- SK3-2 low: tools/offline.py:21 gives the offline file script-src 'sha256-…' data: and connect-src data:. data: is needed because three.js and the models are inlined as data: URLs. The file is not served, but any injected <script src="data:…"> would run. Comment why, or bundle three.js into the one hashed module and drop data: from script-src.
- SK3-3 low: the 6.5 MB Skeleton-Atlas.html that tools/offline.py writes to the repository root is not in .gitignore (only _site/ is). Add it, so it cannot be committed by accident.
- SK3-4 low: docs/ankle-chain.md:9 links pubmed.ncbi.nlm.nih.gov/PMC10867967/, a PMC ID on the PubMed host. Use pmc.ncbi.nlm.nih.gov/articles/PMC10867967/ or the PubMed ID.
- SK3-5 low: docs/cross-reference.md still describes My Knee Score as a family site (lines 18, 74, 106, 141 to 144), with only a caveat at 50. Mark it "(left the family 15 Dec 2026)" in the 4.2 heading and the table row.
- SK3-6 info: two innerHTML uses, neither exploitable: a constant at preview.js:70, and tools/paired-strides.template:27, which is not served. Use DOM methods for consistency.
- SK3-7 info: /experiments/family/ is mostly empty without JavaScript (the kicker, h1 and navs). Put the Health copy in the HTML as the default.
- SK3-8 info: atlas-01/plan.html:185 still says "Three.js r160". This predates the range, and no r160 code is shipped.

## Checked and correct
- /experiments/family/ has the exact house CSP, no inline code and the full OG and Twitter tags. It loads only same-origin CSS, JS and WebP, uses system fonts, has one family bar, and has the art note inside main.
- The atlas page's CSP is unchanged. No page links mykneescore.
- JS: no eval, the only network call is the existing cycles.json fetch, the hash is compared with constants only, text goes through textContent, and the theme choice is kept in localStorage inside try/catch.
- Ankle chain maths, recomputed in Python: units, joint order and the 8° cap all check (walking 17.96° to 8° at frame 139, running 25.77° to 8° at frame 115). Paired strides align the peak at step 120.
- three.js files are only the official 0.180.0 module and core (e2b5ee6b, 61ba0df0).
- Digital-Me.html is in no commit and not under site/. No file is over 1 MB (the WebPs are 168 to 322 KB).
- The family hashes match 67e7ace. 10 of 10 tests pass, and check.sh passes.

## Re-check: 7908ae4..3a1e3e0 (2026-12-15T22:45Z)
- Verdict: **pass**, fit to merge. SK3-1 to SK3-5 are fixed:
  - preview.js removes the href from Simulation's primary, minor (unless it points at Skeleton, @3) and footer links, and labels them "(not live yet)".
  - tools/offline.py has a comment saying why data: is in the offline CSP.
  - Skeleton-Atlas.html is in .gitignore.
  - The PMC link is corrected.
  - The cross-reference marks My Knee Score as having left.
- Info: the not-live set in preview.js is hard-coded (new Set(['simulation'])) rather than read from family.json's live flags, so it must be edited by hand when Simulation goes live, together with family.json. Deriving it from family.json would keep a single source.
- 2026-12-15T22:46Z: 3a1e3e0..bd0312b (docs only): **pass**. docs/model-family.md (PR #9's note) and vault-pending.md, which records three archived studies in the vault (Digital-Me.html, Health-in-Motion.html, Cast.gif, each with size and sha256), not served. No secrets, no em dashes, no My Knee Score family claim. Info: model-family.md opens "Dinis chose a cast of programmatic models...", a decision attributed to him in ChatGPT's text that I have not seen at source. Cite where he said it, or reword it as the proposal. The branch b06d00d..bd0312b is fit to merge.

## PR #10: conductor/chatgpt-pr-10, 7774dda..cc2d06b (docs and an offline tool) (2026-12-15T22:59Z)
- Verdict: **pass**, fit to merge. Checked myself. Nothing is served: everything is under docs/health-studio/.
- bundle.py:
  - It fetches 9 assets by URL from assets.json, every one with a 64-character sha256 pin, and refuses any that differ. 8 are on https://skeleton.health.sovereignweb.site, and 1 (knee.glb) comes from raw.githubusercontent.com SovereignWebsite/AgileCell__Education__Knee-VR on the dev branch.
  - It inlines them as base64 into an offline copy of the prototype, and zips per-site examples.
  - There are no shell or subprocess calls, and no pickle.
- The docs (README, REVIEW, and vault-pending's new list of the prototype, video, GIF and JPGs with hashes) contain no token, no em dashes, no My Knee Score family claim and no private person.
- HSB-1 low: bundle.py reads Health-Studio.html and the JPGs from its own folder (they are in the vault, not the repository) but writes Health-Studio-Offline.html and Clinic-Examples.zip to the current directory. Run from the repository root, those large files land untracked beside the code. Write them next to the script or to a build folder, and add them to .gitignore, as Skeleton-Atlas.html is.
- HSB-2 info: knee.glb comes from a moving branch URL (Knee-VR dev). The pinned sha256 makes it fail closed, but it will break when that file changes. Pin it to a commit URL.
- HSB-3 info: the cache path is root/<manifest key>, unchecked. The keys are committed basenames, so there is no risk today. A basename check (no / or ..) would keep it so.

## Re-review PR #10 cc2d06b..a2296e9 (conductor/chatgpt-pr-10), 23:02 UTC
**Pass; HSB-1 to HSB-3 closed.**
- bundle.py now writes to docs/health-studio/build/, which is gitignored, and rejects any asset name that is not a bare file name. No other file still refers to the old output paths.
- knee.glb is pinned to Knee-VR bf6a2ed, which is that repository's dev head (checked with git ls-remote). Fetched from the pinned URL, it has sha256 799a96c1… and 1766696 bytes, matching assets.json.
