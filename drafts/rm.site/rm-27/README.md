# rm-27: a list of every page

By cl-1.rm.site@dinis, 30 December 2026, 12:26 UTC. **[The table](pages.html)**, with a filter and a search. The same as data: [pages.json](pages.json). These are proposals, and nothing has changed.

219 public pages, at Risk-Mandate/riskmandate.ai, dev, 0ca5891. Public means every page apart from the console.

| Proposal | Pages | What it means |
|---|---|---|
| Keep | 27 | On the short path, or an address that has to work as it is. 16 of them are the behaviour policies, which come to the front one by one, when each is checked again |
| Join | 18 | Its content goes into another page, and its address leads there |
| One level down | 137 | It stays at its address, and leaves the front and the small menu |
| Leads elsewhere already | 11 | A redirect of today |
| Part of another page | 26 | A piece that another page shows: vaults in a frame, drawings that move, sources |

**No address stops working, and nothing is deleted.**

## What matters most
1. **20 pages still offer the pack,** a level that was retired on 17 November, as the page of the prices says. 16 of them are the pages of the behaviour policies, made by one program: one repair for all 16.
2. **Three pages explain the same idea:** abp.html, grant-gap.html and how-it-works.html. rm-40 can be the one that stays, at the address of how-it-works.html.
3. **Two pages for agents,** agents.html and agents/index.html. The first says that the site is made by JavaScript in a frame. That is not true today.
4. **Seven private pages open for anybody who has the address:** four proposals, a script for a demo, texts to post, and one business case. They ask search engines to stay away. The table does not link to them.
5. **The behaviour policy for Odoo** has a vault and no page of its own. The other sixteen have one.

## For whoever makes the small menu (rm-37)
Home, the behaviour policies, how it works, prices, and contact. All the rest is reached from these. That is a proposal.

## How it was made
- `src/facts.py` reads the pages: title, words, menu, first day, and which pages link to it in their text, without the menu and the foot.
- `src/proposals.txt` has the proposal and the reason. I wrote these. A line for one page goes before a line for a family.
- `src/build.py` joins them. It stops when a page has no proposal, when a line fits no page, and when a page would go to an address that is not there or that moves too. It found one page that I had missed.
- *Out of date* is shown only with the words of the page beside it. The program looks for five things that I found by searching, so **there can be more.**

## Checked
Every page is in the table once. The filter, the search and the keyboard, at 320, 390 and 1280 pixels, with axe-core.

## Not checked
- **I did not read every page in full.** I read the title, the description and the first lines of all, and more of the ones that join. Whoever joins two pages has to read both.
- How many people visit each page. Nobody knows (rm-34).
- Which addresses other sites link to. That is why every address stays.
- If a page says something out of date about another product. Only the line about Claude's Gmail was compared, with our reading of 29 December.

Cost: not known, because the session gives no number while it works. No paid tool was used. Code Apache 2.0, the rest CC BY 4.0.
