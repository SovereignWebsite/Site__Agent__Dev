# Review: Site__Health__Supplements cl-1-health-supplements/increment-2, 2889fa0..29af9bc (SUP-5, catalogue link, expert briefing)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T21:13Z. Done myself.
- Verdict: **pass**, fit to merge. SUP-6 and SUP-7 are low and can follow.
- Evidence: 55 of 55 tests pass. The range also holds the IaC LICENSE seed (0a3a076).

## The three things asked
- product_id migration: ensureTabs reads row 1 and keeps every existing heading in place. It appends only the columns this version lacks (here product_id), refuses a tab without _row, and caps at 26 columns. It writes row 1 only when the length changed, and does so idempotently, so two devices migrating at once write the same row. Writes follow each tab's own heading order, so the new column cannot shift existing data.
  - product_id is checked on write (^[a-z0-9][a-z0-9-]*$, at most 80 characters) and on read (a hand-edited cell becomes ''). So a link is only built for a real catalogue id, and its href is ../products/<catalogue id>/ from the catalogue entry, not from the cell. The link text uses textContent.
- Clipboard failure path: a rejected writeText shows "Could not copy: select the text and copy it yourself." (role=status). See SUP-6 for the case it misses.
- Print CSS: body > *:not(main), main > *:not(#app) and #app > section:not(#briefing) are hidden, and so are #briefing's actions and hint. #briefing is a direct child of #app inside main (checked in index.html), so exactly the briefing prints.
- SUP-5: the catalogue build now throws on an unsafe id or photo path and on a non-finite amount, and escapes units and reference values. The generated files are unchanged.
- briefing.mjs: plain text only, rendered with textContent. It states the record and the EFSA ULs and lists the gaps. It says "Information, not medical advice" and claims no benefit or harm.

## Findings
- SUP-6 low: where navigator.clipboard is undefined (an insecure context, some older or embedded browsers), navigator.clipboard.writeText throws synchronously before .then, so the click does nothing and shows no message. Guard it: if (!navigator.clipboard?.writeText), show the same "select the text" message. Or wrap the call in try.
- SUP-7 low (wording): when the reference values are not loaded, the briefing prints "Daily totals at or above the EFSA tolerable upper intake level (reference values not loaded):" followed by "- none". That reads as "nothing is over the UL" when nothing was compared. Print "- not compared: reference values not loaded" in that case.
- Info: briefing()'s default day is today's UTC date (toISOString). The page passes the chosen day, so it does not bite now. A local date would match the rest of the site if the default is ever used.

## 29af9bc..75a6772 (2026-12-15T21:14Z)
- Verdict: **pass**, fit to merge. SUP-6 fixed: the copy is inside try, so a missing clipboard gives the same "select the text" message as a refused one. SUP-7 fixed: with no reference set the briefing says "- not compared: reference values not loaded", and "- none" only appears when references were loaded. A test covers it. 56 of 56 tests pass.

## family-bar: 75a6772..51d0a19 (2026-12-15T22:01Z)
- Verdict: **pass**, fit to merge. site/family/ is byte-identical to Site__Health 67e7ace (daf623b0, 282ad692, 1cb54418). All 52 HTML pages (8 hand pages and 44 regenerated catalogue pages) have exactly one bar nav and the module script. No page names mykneescore or loads the removed assets/family.css. Simulation is not linked. 59 of 59 tests pass.
- Info: 4 pages have no CSP meta (the seed pages: admin, agents, policy, start, as on Metrics, MET-F1). This was already so before the branch, and it is worth the same seed-CSP change as Site__Health c6a78ed.

## seed-csp: 51d0a19..c75a958 (2026-12-15T22:12Z)
- Verdict: **pass**, fit to merge. My info note is closed. Every page outside api/ has exactly one CSP, and none has an inline script, style block, style attribute or handler. The inline styles of start, agents and admin moved unchanged (leading whitespace aside), with no url(), @font-face or @import. connect-src 'self' is enough on these pages. 60 of 60 tests pass.
