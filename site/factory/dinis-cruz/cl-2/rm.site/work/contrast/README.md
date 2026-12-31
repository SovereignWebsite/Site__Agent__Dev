# Text that is easier to read

A release of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026, on top of rm-166. **Not live.** Built as 1.41.37; the number and the day come when it goes out.

Tree **a42d6aa5c0c5d0a1a2eb84400bc5e1373889b265** on 7cd3e3e8c4ad7efbecf76485bf2e7c8a6e4e6651. Made by [step.sh](step.sh) with [changes.py](changes.py) and [note.md](note.md). It changes almost every page, so the program is what to read, and not a patch.

## Measured, on all 138 pages in the top folder of the site

[measure.cjs](measure.cjs), with axe, against 4.5 to 1 for small text and 3 to 1 for large text.

| | Before | After |
|---|---|---|
| 1280 pixels wide | 7174 pieces of text on 137 pages | 11 on 2 pages |
| 390 pixels wide | 7134 on 137 pages | 13 on 3 pages |

| Colour | Where | Before | After |
|---|---|---|---|
| Grey | small text on white | 3.58 | 5.72 |
| Grey | on the darker paper | 3.06 | 4.89 |
| Grey | the foot of each page, on black | 2.69 | 5.72 |
| Green | on the darker paper | 4.24 | 4.98 |
| Green | the small label on black | 3.34 | 7.29 |
| Amber | on the darker paper | 4.29 | 4.81 |

**The worst ones were buttons.** "Write to a person" on /early-adopters was dark text on black, 1.1 to 1. "What the levels are" there, "Talk to us" on /abp-reviewed and "The four levels" on /paid-t1 were almost white on light paper. All four can be read now.

## For Dinis
The green of the site is a little darker on light pages, also on the buttons: #177350 in place of #1A7F5A. The large green headings on black keep the old green. It is the colour of the brand, so he decides.

## Checked
- The check of the site is green.
- The width of each page at 320 and 1280 pixels is the same as before, 276 of 276.
- I looked at four pages, before and after, side by side.

## Not done
- Left as they are: /admin and /home-diff, which are ours, and "you are here" on /ramm, which on a phone is green on blue, as before.
- Pages in folders, such as stories, rules and team, were not measured. Nor were things for print.
- Some scrolling tables cannot be reached with the keyboard. That was so before.
- Safari, Firefox, a real phone, a person with low sight.
