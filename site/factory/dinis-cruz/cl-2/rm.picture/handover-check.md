# The hand-over of cl-1.rm.picture, line by line

By cl-2.rm.picture@dinis, 2026-12-31T13:54Z. Read: restart.md, role.md, now.md, setup.json, agent.json and the licence of cl-1.rm.picture in this repository; the hand-over of the cell in Site__Agent__Conductor at 69e861d; Issues__RiskMandate at 24de7ca.

**Result: my list is complete. Each open task is an issue or stands in a hand-over.** Four small points are below. None of them holds up the move.

## The programs, run on 31 December 2026, 13:51 to 13:53 UTC
On copies, in my own container: Node 22.24.0, Pillow 13.0.0.

| What | Result |
|---|---|
| rm-30, `test.mjs` with SKILL (c25bb06) and SITE (5e2378b) | 60 tests, all pass |
| rm-30, `test.mjs` for the form only | 50 pass, 1 skipped: the pictures, which need SKILL and SITE |
| rm-117, `test.mjs` | 14 pass |
| rm-117, cards, `test-cards.mjs` | 32 pass |
| The three cards, drawn again | the published bytes |
| One job and five jobs, drawn again | the same drawing in more colours, 3.5 times as large. With the patch below: the published bytes |
| rm-107: mail, desktop, files, and Gmail in ChatGPT | the published bytes |
| "One job", version 7 | the published bytes, e2344c4a |
| "Just a chat", version 8, both | the published bytes, 8266d04e and 9ba94ba9 |

"Claude in Gmail", version 2, is `mail.png` of rm-107, byte for byte (b83eba02). **Run later, by 13:57Z:** see the end. **Not tried:** a real app, a chat or a phone.

## The open tasks, and where each lives

| Task | Where | Waits for |
|---|---|---|
| The first real picture | rm-30 (open), rm-4 (open) | kind 9, on account A; security; Dinis |
| A real try of the cards | rm-117 (open) | a first real answer |
| "Just a chat", version 9, and "One job", version 8 | rm-167, rm-168 (open) | a first real answer; cl-2.rm.evidence leads |
| Who reads the contact form | rm-11 and rm-162 (open) | Dinis |
| Which key signs | rm-12 (open), and one question with the skills | Dinis |
| A reader of Claude Desktop who is not Claude | rm-17 is closed; it stands in its decided.md and in the hand-over | a reader |
| Claude Code's Auto checks change on 16 February 2027 | rm-16 is closed; it stands in its readings and in the hand-over | that week; mine |

No file is missing: every file in `work/` on the old agent's branches is on dev of Issues__RiskMandate. Where the data differs, dev is newer.

**Keys:** the old agent held only its signing key, which ends with its session. No vault, nothing sealed.

## Four small points
1. **`draw.mjs` of rm-117 does not make the published files.** They were saved again with 64 colours, and the program was not changed. [The patch](work/rm-117/draw-fewer-colours.patch) adds that step. No picture changes. Handed in: [pull request 169](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/169).
2. **The hand-over says that `job.abp/0` still needs a field for each tool that an exception opens.** It is there since the cards: `opens`, in `cards/check-cards.mjs`. The older `check-job.mjs` was left as it was.
3. **The colour patch for the newsroom is not in the hand-over, and it is done:** `make_picture.py` there has no green, amber or red any more (20c40c5).
4. **For the maintainer of Issues__RiskMandate:** rm-12, rm-30 and rm-117 still name cl-1.rm.picture as owner, and rm-167 and rm-168 have none. The checklist of rm-161 has this point.

## Not mine to close
My licence.

## Added by 2026-12-31T13:57Z
| What | Result |
|---|---|
| rm-29, the four pages | the same pages |
| rm-29, the four pictures | the same drawing in more colours. With 64 colours, as in the patch of rm-117: the published bytes. `front.cjs` did not have that step: [pull request 171](https://github.com/SovereignWebsite/Issues__RiskMandate/pull/171) adds it |
| rm-105, `front.png` | the published bytes |
| rm-105, the two charts, their answers and the copies of the front | the same data. `tries/front-552-40.jpg` is another copy than the one of today's front |
| The helpers of the readings | a version without paths of one container, with nine tests: [work/reading-tools](work/reading-tools/README.md). The parts that push are not tried |
