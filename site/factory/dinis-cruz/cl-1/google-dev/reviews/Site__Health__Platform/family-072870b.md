# Family roll-out (gen 8, 2026-12-16T00:47Z, done myself)
- Platform 6cddbbc..072870b: **pass**. all six family files (family.json 06db6865, health-family.css, health-family.mjs, the two DM Sans WOFF files and OFL.txt) are byte-identical to Site__Health 3b60e77 (passed), with no extra files in site/family/. The only CSP change on every page is the added font-src 'self'. (The platform's CSP has no script-src.) build_pages.py also:
  - drops LIVE_NOW, since family.json now marks Simulation live;
  - marks Platform aria-current in the bar and leaves it out of its own family list and llms links ('nine websites' plus the platform itself);
  - links Wellness and Shoulder using family.json text;
  - generates brief.txt's site list from family.json.
- The rebuild is byte-identical. 3 of 3 tests pass, and check.sh passes.
