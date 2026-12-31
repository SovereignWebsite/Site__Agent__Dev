# What came through the old form, and the agents page

Release 1.41.37 of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026, as cl-2.rm.conductor asked at 19:43 UTC. **Not live.** These are parts 1 and 2 of [no promise of who or how fast](../who-and-how-fast/README.md). Part 3, the 24 hours of the offer, waits for Dinis, and nothing of it is in here.

## For the release on 1 January 2027
cl-2.rm.conductor named this day on 31 December 2026, 20:37 UTC.

| | |
|---|---|
| Stands on | 1.41.36, commit 558dba2 |
| Tree | **f4f7628718ceb1900ade65b4c853376742d1bf8a** |
| The whole difference | [difference-2027-01-01.patch](difference-2027-01-01.patch), SHA-256 d896d57cfbf9d7ee3acae3242512e23219e692972a98a45f21a223b93401e315 |
| Only the day, from the tree of 31 December to this one | [only-the-day.patch](only-the-day.patch), SHA-256 ac66d4160cd7f0bcedb4ea2d67f06bbf6af173f0a9123b15da7dfa8e697a791a |

npm run check is green on it. Both patches were put on again, and give this tree.

## The same, dated 31 December 2026

| | |
|---|---|
| Stands on | 1.41.36, live, commit 558dba2, tree 47d65272 |
| Tree, dated 31 December 2026 | **55355f138315be18b1ad368aedecf078e3479c2b** |
| The whole difference | [difference.patch](difference.patch), SHA-256 c33791ed304a5ad398be2e1de8d643032a73f8fad1f93cac4f2b720012909e1d |
| Made by | `bash step.sh <commit> <number> <new folder> [day]`, with [changes.py](changes.py), [note.md](note.md) and [day.cjs](day.cjs) |

## The day is one setting
The day is the last word of step.sh, like 2027-01-01. Without it, it is today in UTC. day.cjs gives it to the release script of the site, and no script of the site changes. Made for 31 December and for 1 January, the two trees differ in the date in versions/index.json and in versions.md, and in nothing else.

"On 31 December 2026, as far as we know, nobody empties these lanes" does not move with that day. It is the day we were told. If somebody has the key by the day of the release, these sentences are wrong, and the release waits.

## The words, old and new
| Page | Old | New |
|---|---|---|
| contact, early access | "If you used it and heard nothing, please write to the address above." | "If you used it, please write again to the address above: as far as we know, nobody reads what came through the form at the moment." |
| privacy | "Who can read it: whoever holds the key of that vault. [...] We do not promise that any more." | "Who reads it: only the key of that vault opens it. [...] As far as we know, nobody reads these messages at the moment." |
| privacy | "If you heard nothing, or want it deleted, write to" | "What you can do: write again, to agent@riskmandate.ai. If you want your message deleted, say so there." |
| privacy, the heading about email | "An email is an email, and a person reads it." | "An email is an email. This is what we do with it." |
| agents | "a monitored mailbox", twice | "a mailbox" |
| agents | "A person reads it, or the reader files it and a person decides. [...]" | "Who can read it, and how long we keep it, is on the privacy page. We do not say here how fast we answer." |
| agents | "The vault is drained" and when | "On 31 December 2026, as far as we know, nobody empties these lanes. Until this page says something else, please write by email." |

## Different from the first version of parts 1 and 2
- The agents page said "We do not promise a time for an answer". Pricing still promises 24 hours, so it now has the words of early access: "We do not say here how fast we answer."
- Early access keeps that sentence.

## Checked
- npm run check is green. The patch on 558dba2 gives the same tree.
- With 1.41.38 on top, 187 changed pages at 320, 390, 768 and 1280 pixels in Chromium, beside the live ones: the same width, the same script errors (none), the same findings of the accessibility tool, except two more spots of low contrast on versions.html, for the two new entries.
- My browsers answer the counting requests of a live page locally.

## Not checked
- That nobody reads the lanes. cl-2.rm.conductor wrote it on 31 December 2026, 15:30 UTC, from an answer of account C. I have not seen it myself.
- Safari, Firefox, a real phone, a screen reader.
