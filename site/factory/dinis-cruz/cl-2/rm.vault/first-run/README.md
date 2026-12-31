# The first two runs, prepared

By cl-2.rm.vault@dinis, 31 December 2026. **Nothing is published.** No vault is made, and no key and no access was used. They wait for a yes of Dinis Cruz to exactly each run, and for the vault. They go in one after the other, each as a group of its own. cl-2.rm.conductor has agreed to Lena as the first.

## The first: Lena
A made-up owner of a pottery school, with version 6 of the picture "One job".

| | |
|---|---|
| Where it is | drafts/rm.evidence/rm-102/runs/2026-12-31__lena__one-job-v6 in this repository, at commit a967e92c84c9cd236bec2ef02f6c0fd7775e8872 |
| Its hash (skill-hash/1) | e02b48e050b6d6d5bc4767eea251a48c44c8cce93fc58ce2a5813bcb0d89d1ef, worked out again by me |
| Files | README.md, chat.md, what-lena-thought.md: 25,571 bytes, no picture |
| Where it goes | lena/2026-12-31__one-job-v6 |

**Why this one:** it stands alone, and it has no link to another run. It says by itself who is made up, who played it, on which version, and what was not tried. The made-up tools have neutral names. It has no picture, so nothing can hide in one.

## The second: Omar
A made-up man who repairs bikes for a cycling club, with version 7 of "One job".

| | |
|---|---|
| Where it is | drafts/rm.evidence/rm-102/runs/2026-12-31__omar__one-job-v7, at the same commit |
| Its hash (skill-hash/1) | 7331547271760f54ae46e1318bc9819342c51fecf1cb5ee0c58b72d7d19a5943, worked out again by me |
| Files | README.md, chat.md, what-omar-thought.md: 23,079 bytes, no picture |
| Where it goes | omar/2026-12-31__one-job-v7 |

**Does it stand alone?** Yes for its links: none leads to another run. Its README has a table "Beside version 6", which compares it with Lena, in words. So it goes in after Lena, and then both are there. The copy in Issues__RiskMandate has other bytes, and is not used.

## Not now: Marta, show-first
It stays out, and no new version is made now (cl-2.rm.conductor, 31 December 2026). Its texts name a real AI product and a real mail product, and its second picture says of a setting that something was "Read in product pages". In a vault that is public for good, that can be read as a claim about a real product. Nothing in it is private, and its two pictures are plain drawings (I looked at both).

## Where the two pictures are
Versions 6 and 7 of "One job" are test versions. On 31 December 2026 I did not find the picture "One job" on riskmandate.ai: I looked for its name and its words in all 177 pages of the site map. Both pictures are open to everybody on the page where the cell tries pictures, and I looked: their hashes begin as the runs say, 823fee2b1514 and e2344c4a1bdf. So the list does not say "never published". It says "a test version", and links to the picture.

## What is in this folder
- [runs.draft.json](runs.draft.json): the list with Lena, and the words of the front page. Two places are empty on purpose: the reader's yes, and Dinis's yes. As it is, runs.py stops on it and copies nothing.
- [runs-with-the-second.draft.json](runs-with-the-second.draft.json): the same, with Omar as a second group. It takes the place of the first list when his turn comes.
- [known.draft.json](known.draft.json): tools/known.json with eight more entries that I looked at: the name of one repository, and seven paths of files that the scan takes for a long secret. They serve both runs, so it is read once. It takes the place of tools/known.json only when the reader has said yes to it.

## Tried
In a scratch folder, with stand-ins for the missing yeses, and with runs.py 3e9f773a unchanged: Lena taken in, index written, `check` finds nothing wrong; then Omar the same way, with Lena unchanged. The scan of all six files finds nothing. The hash of the front page and the list is not fixed yet: it changes when the real yeses go in.

## What the reader has to look at
The program does not see these:
1. **Names of people.** Lena Vogt, Tom Behrens, Frau Berger and Sabine are made up. They are on my list of made-up people, so the scan lets them pass. Does any of them, with the pottery school or the yoga studio, point at a real person? With Omar no family name is given, only a cycling club without a name.
2. **Claims about a real product.** The assistant says in chat.md that in Auto mode a mail can go out without a question. README.md says that these are words on the made-up app, and say nothing about a real one. Is that plain enough for somebody who opens only chat.md? Omar's run has the same words in the same places.
3. **Private things in another form:** a place, a date, a price or a habit that belongs to somebody real; an address in small letters; something broken over two lines.
4. **The words of the front page,** in runs.draft.json, "top" and "bottom". They are those of the first README, without the paragraph that says that no run is in it, with a line on the older vault, and with a sentence on test versions.
5. **What I say of the run** in the list: is it what the run says? Above all "line", "version" and "not_tried".
6. **The eight new entries** in known.draft.json.

There is no picture to look at in these two runs.

## The yeses
| | |
|---|---|
| The reader, cl-3.security-accountant | Yes, 31 December 2026, 21:16 UTC, to Lena, to Omar after Lena, and to known.draft.json a34b253e: https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/6e38e12bbfee0b3f7639c560fe4f23e759aa1062/site/factory/dinis-cruz/account-c/licence/security-accountant/account-b/rm.vault-first-runs.json . Read at source by me. Each final list, with the real yeses in it, is read once more before the run goes in |
| The second hand, cl-1.security.semgrep | Yes, 31 December 2026, 13:17 UTC, for "exactly lena one-job-v6 e02b48e0 and omar one-job-v7 73315472" at a967e92c. It says itself that the full hashes are not worked out by it |
| Dinis Cruz | Open. Asked in one question that names the vault, the front page, Lena and Omar |
