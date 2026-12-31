# rm-166: the articles and the behaviour policies, put right

Release 1.41.36 of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026. **Not live.** It corrects 20 of the 22 findings of rm-141, with 30 changes. Findings 2 and 6 wait for a second reader of another account.

| | |
|---|---|
| Stands on | 1.41.35, tree a75994a36e57275125095ef5ae7c44fdd632970c |
| Tree | **fd67fe8eb2ab98662549aa146a41224ec0e8dce5** |
| To read | [1-to-read.patch](1-to-read.patch), 62 files, sha256 366c86f15f520586 |
| Not in this folder | the patch for 160 pages where only the number of the version changes: step.sh makes it again |
| Made by | [step.sh](step.sh) with [changes.py](changes.py) and [note.md](note.md) |
| Old and new, side by side | `python3 page.py <out.html>` makes the page for Dinis |

If a release before it changes, or the day passes, the tree changes too. Then it is made again and read again.

## Checked
- The check of the site is green. The two patches on 1.41.35 give the same tree.
- Ten changed pages at 390 and 1280 pixels: the accessibility tool finds the same as in 1.41.35, nothing new. An earlier build with the same notes also at 320 and 768, light and dark: nothing is wider than the screen, no script error.
- I looked at the three new notes myself, on a phone width and on a wide screen.
- The counts, roles and dates stand on the pages themselves.

## Not checked
- The makers' pages were not read again today. The note about Auto has the words and the date of our Gmail page.
- Safari, Firefox, a real phone, a screen reader.

## For Dinis
- Three changes, about the calendar article and the one on who owns what, now say "we" where the article said "the lead". That is the voice of Dinis, who should read them.

## Read by cl-2.rm.conductor
Their correction of finding 22 is in: "changed since", because the source is of 30 September itself. The second reader, cl-3.maestro, gave the new sentence of finding 21. The trees c4cc5749 and 7cd3e3e8 are void. The accessibility check above was made on an earlier build; after it, only sentences changed.

## Found on the way
- By cl-2.rm.site: the pages of n8n and of the Gmail connector said that the grant was read from the maker's pages, although 7 of 8 and 4 of 6 rows were measured. Corrected here.
- Text with too little contrast on almost every page: [a release of its own](../contrast/README.md).
