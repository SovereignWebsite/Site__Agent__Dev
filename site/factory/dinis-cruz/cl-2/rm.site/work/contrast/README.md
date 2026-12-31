# Text that is easier to read

Release 1.41.39 of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026. **Not live.** It takes the place of the first version, tree 0ef1cad8.

| | |
|---|---|
| Stands on | [1.41.38](../rm-166/README.md) of 1 January 2027, tree d735d8f1e2736a9ea58942da6091cee7db5a2efd |
| Tree, dated 1 January 2027 | **2a352fe1d445b14ca33abe5af6c7d4faf518e602** |
| The whole difference | [difference.patch](difference.patch), SHA-256 0807579398012d5a95fa0d5a5bac55d1e32d339e987529c7ea83e269f0ae412e |
| Made by | `bash step.sh <commit> <number> <new folder> 2027-01-01`, with [changes.py](changes.py), [note.md](note.md) and [day.cjs](day.cjs) |

It changes almost every page, by the shared colours. So changes.py is the quick way to read it.

## Measured, on 223 pages, those in folders too, without /admin
[measure.cjs](measure.cjs), with axe, against 4.5 to 1 for small text and 3 to 1 for large text. After, with 1.41.40 on top.

| | Before | After |
|---|---|---|
| 1280 pixels wide | 10421 pieces of text on 197 pages | 1047 on 11 pages |
| 390 pixels wide | 10308 on 197 pages | 1046 on 12 pages |
| versions.html | 194 | 0 |

No page has more than before.

**What is left** is on pages that are records, drafts or sources: archive, home-diff, the pages of web-summit-2026, the deck, the brand source, scenarios, and "you are here" on /ramm on a phone. The newsroom map of the summit has 718 of them.

| Colour | Where | Before | After |
|---|---|---|---|
| Grey | small text on white | 3.58 | 5.72 |
| Grey | on the darker paper | 3.06 | 4.89 |
| Grey | the foot of each page, on black | 2.69 | 5.72 |
| Green | on the darker paper | 4.24 | 4.98 |
| Green | the small label on black | 3.34 | 7.29 |
| Amber | on the darker paper | 4.29 | 4.81 |

## The buttons, 60 of them
The worst ones were buttons, and axe says nothing when words have the very colour of the paper. [buttons.cjs](buttons.cjs) works it out for all 569 buttons.

| | Before, to 1 | Where |
|---|---|---|
| Nobody could see them | 1.00 | "The four levels" on paid-t2, paid-t3, paid-t4, engagements and the first page of /rules; "The ten questions" on engagements; "Level 3 at no cost, for early users" on the first page of /rules; "What RiskMandate is" on the interview page |
| Almost nobody | 1.08 | "The four levels" and "More rules" on each of the 24 pages under /rules; one each on abp-reviewed, early-adopters and paid-t1 |
| Almost nobody | 1.11 | "Write to us" on early-adopters |

They have the button for light paper now, or the one for a dark band, as on /contact. One is left, on a draft: web-summit-2026/home-proposal.html, 2.18.

## For Dinis
The green of the site is a little darker on light pages, also on the buttons: #177350 in place of #1A7F5A. The large green headings on black keep the old green. It is the colour of the brand, so Dinis decides.

## New since the first version
- 56 of the buttons, one link on /contact and one on /agents. The first version was measured on the pages in the top folder only, and said so.
- Two buttons have mail links now, so changes.py looks for those.

## Checked
- npm run check is green, and the patch gives the same tree.
- 224 pages at 320, 390, 768 and 1280 pixels in Chromium, beside 1.41.38: the same pages are too wide, no script error, and apart from the contrast the accessibility tool finds the same.

## Not checked
- /admin, and things for print. Safari, Firefox, a real phone, a person with low sight.
