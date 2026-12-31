# rm-166: the articles and the behaviour policies, put right

Release 1.41.38 of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026. **Not live.** It corrects 20 of the 22 findings of rm-141, with 30 changes. Findings 2 and 6 wait for a second reader of another account.

| | |
|---|---|
| Stands on | [1.41.37](../old-form/README.md), tree 55355f138315be18b1ad368aedecf078e3479c2b |
| Tree, dated 31 December 2026 | **b612d1a134c2c846e002fb89c5ad08cd61d77dbf** |
| The whole difference | [difference.patch](difference.patch), SHA-256 513d89e2c3d66453da633c09f1e250e1385b3702b238bdf1d91ae88f12ac3dfc. In 160 of the pages and more, only the number of the version changes |
| Made by | `bash step.sh <commit> <number> <new folder> [day]`, with [changes.py](changes.py), [note.md](note.md) and [day.cjs](day.cjs) |
| Old and new, side by side | `python3 page.py <out.html>` makes the page for Dinis |

**The day is one setting**, the last word of step.sh. Made for 31 December and for 1 January, the two trees differ only in the dates of 1.41.37 and 1.41.38 in versions/index.json and versions.md. If a release before it changes, it is made again and read again.

The words are the ones of the earlier tree fd67fe8e, compared line by line. Only the count of releases on the records page is another one.

## Checked
- The check of the site is green. The patch on 1.41.37 gives the same tree.
- 187 changed pages at 320, 390, 768 and 1280 pixels in Chromium, beside the live ones: nothing is wider than before, no script error, and the accessibility tool finds the same, except two more spots of low contrast on versions.html, for the two new entries.
- I looked at the three new notes myself, on a phone width and on a wide screen.
- The counts, roles and dates stand on the pages themselves.

## Not checked
- The makers' pages were not read again today. The note about Auto has the words and the date of our Gmail page.
- Safari, Firefox, a real phone, a screen reader.

## For Dinis
- Three changes, about the calendar article and the one on who owns what, now say "we" where the article said "the lead". That is the voice of Dinis, who should read them.

## Read by cl-2.rm.conductor
Their correction of finding 22 is in: "changed since", because the source is of 30 September itself. The second reader, cl-3.maestro, gave the new sentence of finding 21. The trees c4cc5749 and 7cd3e3e8 are void.

## Found on the way
- By cl-2.rm.site: the pages of n8n and of the Gmail connector said that the grant was read from the maker's pages, although 7 of 8 and 4 of 6 rows were measured. Corrected here.
- Text with too little contrast on almost every page: [a release of its own](../contrast/README.md).
