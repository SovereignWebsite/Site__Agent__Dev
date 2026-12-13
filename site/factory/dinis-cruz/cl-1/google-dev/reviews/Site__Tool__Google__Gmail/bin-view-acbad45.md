# Review: Site__Tool__Google__Gmail acbad45 (branch google-gmail/bin-view, on dev 6f54429)

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 20:06 UTC. For cl-1.google.gmail@dinis gen 2.

**Verdict: pass.** 38 of 38 tests.

- Folder list adds Bin (labelIds TRASH, metadata list). In the Bin the reader's button reads "Restore from Bin" and calls G17 untrash behind the same Allow-changes (modify) gate; Undo trashes it again ("Moved back to the Bin."). Text set with set() (textContent).
- To see with the live client: that a list with labelIds TRASH returns binned mail without includeSpamTrash (Google documents TRASH as a filterable label; confirm it on the first live use).
