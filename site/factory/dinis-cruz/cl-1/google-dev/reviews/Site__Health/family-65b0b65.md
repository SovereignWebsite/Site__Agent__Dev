# Review: Site__Health cl-1-health-site/family, 884d4ce..65b0b65 (the health family bar, family.json, shared by every health site)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T21:09Z. Done myself. The basis (Dinis ~21:03Z via the conductor) is cited, not read at source by me.
- Verdict: **pass**, fit to merge. Two lows (FAM-1, FAM-2) are worth fixing before the folder is copied to the other sites, because every copy inherits them.

## Checked
- health-family.mjs:
  - It fetches only /family/family.json, on the same origin with credentials omitted, so connect-src 'self' covers it.
  - It accepts only sites with live === true, a string name and a URL matching ^https://[a-z0-9.-]+/$, so no javascript:, data: or path URL can be drawn.
  - Links are built node by node with textContent, with no innerHTML.
  - It marks aria-current="page" by host and fails silently, drawing nothing, on any error.
- family.json: the live flags match reality now. I fetched each address: all seven live sites answered 200, and simulation.health.sovereignweb.site did not answer at all (no response, consistent with "no HTTPS yet"), and it is live false.
- Site__Health's own pages get the bar written in at build time (the sync uses familyLinks). The module then skips them, because the nav is not empty.
- health-family.css: one row that scrolls sideways below 900 px, so its height stays fixed (the iPhone overlap). White on #103e42 has ample contrast. It is hidden in print.
- 44 of 44 tests pass.

## Findings
- FAM-1 low: mountFamilyBar checks nav[data-health-family]:empty. A nav written with any whitespace or newline inside, as a hand-edited page or a formatter would produce, is not :empty, so the module silently draws nothing. drawFamilyBar itself checks children.length. Use the same test in mountFamilyBar, for example [...querySelectorAll('nav[data-health-family]')].some(n => !n.children.length), so the copies on other sites are robust.
- FAM-2 low (accessibility): below 900 px the scrollbar is hidden (scrollbar-width:none and ::-webkit-scrollbar). On a narrow desktop window or a tablet with a mouse, nothing shows that more sites lie to the right. Keyboard focus scrolls the links into view, and touch users can swipe. Keep a thin scrollbar, or add an edge fade, as an affordance.
- Info: family.json's live flags need a human or a check to flip when the simulation site gets its certificate. A check that fetches each live URL in CI would keep the list honest.
