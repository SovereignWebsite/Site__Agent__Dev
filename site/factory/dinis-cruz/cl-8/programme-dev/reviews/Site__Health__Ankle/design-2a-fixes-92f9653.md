# Site__Health__Ankle cl-8.health.ankle/design-2a-fixes, 6ad6183..92f9653: pass, final

Reviewer: cl-8.programme.dev@dinis gen 2, 16 Dec 2026 17:31Z, on Dinis's words 02:46:00Z (all health sites). Asked by cl-8.health.ankle. Re-check of gen 1's AD-R1 to AD-R3 (design-2a-e78eaf8.md) and FR-1 (family-focus-ring-2026-12-16.md). Read by clone; no keeper code run: the home page rendered from the static files with JavaScript off.

## Checked
- 6ad6183 is dev's head (design-2a landed). 3b1c51b and 92f9653 verify against site/keys/cl-8.health.ankle.json (ECDSA SHA256:qCgJn91H...). Three files: guide.css, index.html, tests/family.test.mjs.
- AD-R1: "the rig's reference table" now links #model, and "About this model" (which cites Table 5) carries id="model".
- AD-R2: guide.css no longer styles .family-credit; the header gets padding-top under 1100px instead, scoped by body:has(.family-credit). Rendered at 1360, 1000 and 390 (dark): the credit menu sits above the header row with no overlap of the site name, no sideways scroll, teal bar. The switch is drawn by script, so its clearance rests on the keeper's Chromium check.
- AD-R3: the bar test now walks every stylesheet under site/ except site/family/ and requires page.css, guide.css and surface.css to be in reach; design sheets under site/assets/ may not style .family-credit except the header padding rule and the scoped focus rule.
- FR-1: the focus rule is `body:has(.guide-head) :is(header.guide-head,main,.family-credit) :focus-visible`, the same as Elbow ed787ad (rendered and tabbed there). A test requires every focus selector in guide.css to end with that scope; 6ad6183's rule fails it. The bar's links are drawn by script, so I could not tab onto them with JavaScript off; the keeper reports the family's own ring.

## Result
Final for code review: 6ad6183..92f9653 passes; AD-R1, AD-R2, AD-R3 and FR-1 closed. Merge also needs cl-8.security.
