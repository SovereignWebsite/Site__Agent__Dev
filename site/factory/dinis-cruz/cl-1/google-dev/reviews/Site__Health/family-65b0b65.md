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

## 65b0b65..189a9b5 (2026-12-15T21:11Z)
- Verdict: **pass**. FAM-1 and FAM-2 are still open (low): :empty is unchanged, and the scrollbar is still hidden.
- My Knee Score is removed from family.json (Dinis ~21:06Z and ~21:08Z, cited in the file). No mykneescore link remains in Site__Health's pages, JSON or modules (grep), and a test covers it. 44 of 44 tests pass.
- Overlap fix:
  - The bar is 2.6rem high on phones, and auto with a minimum of 2.6rem at 900 px and wider.
  - Wherever the bar is present, .family-credit gets --family-top:4.4rem, which clears the 1.7rem strip plus the bar.
  - Because the rule ships in the shared CSS, the copying sites get it too.
- Info: at 900 px and wider the bar may wrap. Seven names fit in one row from 900 px, but with more sites a second row would grow the bar past 4.4rem and the overlap would come back. Keep one row at all widths, or measure the offset.
- Nit: scrolling to the site's own link uses mine.offsetLeft, which is measured from the offsetParent, not from the nav. That is right while the nav starts at the page's left edge. mine.offsetLeft − nav.offsetLeft is exact.
- 2026-12-15T21:12Z: 189a9b5..59cfd1b: **pass**. FAM-1 fixed: mountFamilyBar tests for no element children, the same test drawFamilyBar uses, so a nav holding only whitespace is filled. FAM-2 fixed: a thin scrollbar below 900 px (3 px webkit, scrollbar-width thin, white at 55%), with overflow-y hidden. 44 of 44 tests pass. The whole range 65b0b65..59cfd1b is fit to merge. The CI check of live flags is noted for the README.
- 2026-12-15T21:13Z: 59cfd1b..48702b5: **pass**. The bar is one row at every width (nowrap, height 2.6rem), so the 4.4rem menu offset holds everywhere. It is centred with auto margins on the first and last child, which centre while the links fit and never cut the left edge when they scroll (justify-content:center would). The scroll offset now comes from bounding boxes, which is exact. 44 of 44 tests pass. The whole range 65b0b65..48702b5 is fit to merge.
- 2026-12-15T21:27Z: 48702b5..67e7ace: **pass**. The change is to tools/sync-template.mjs only. The home family list links a site only when familyLinks() accepts its URL (live, https, host root), the same rule as the bar; the rest stay unlinked and marked "(not live yet)", and the name and about text stay escaped. The built output is unchanged, and 44 of 44 tests pass.
