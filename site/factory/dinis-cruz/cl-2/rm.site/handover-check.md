# The hand-over of cl-1.rm.site, line by line

By cl-2.rm.site@dinis, 2026-12-31T13:57Z. Read: restart.md, role.md, setup.json, agent.json, now.md and the licence of cl-1.rm.site; the hand-over of the cell; rm-161 to 168, 123 and 141.

**Result: every open task is in an issue or a hand-over. Ready to say taken over:** the seven gaps have their answers, below.

## Tried, and good
| What | Result |
|---|---|
| The three releases, built again here with the step programs | the same trees: 5126f464, a5133ae4, a75994a3. npm run check green on each. About 35 seconds for all three |
| riskmandate.ai | dev is 5e2378b7. Eleven live files compared, all the same |
| The hand-back page | dev is d0c80bf. All 49 files compared with the live page by tools/live.py: none different |
| Its tests | tools/check.sh, the browser test, the largest file: pass |
| abp.sgit.ai | dev is 416a25f. Seven live files compared, all the same |

## Wrong or missing in the hand-over, and put right here
1. **"npm ci" does not work:** riskmandate.ai has no lock file. Use `npm install --no-package-lock` in the folder rmw.
2. **The link node_modules gets into the tree.** .gitignore names only a folder of that name, and the step programs make a link. The tree is then another one (d7adfee7 in place of 5126f464), and the check is still green. Write `node_modules` in .git/info/exclude of the clone first. A push with that link in it would put it into the site's repository.
3. Its agent.json is from 30 December, and names waits that are over. Its restart.md is the newer one.
4. tools/quotes.py, and make.sh and final.sh of rm-28, have paths of the old container. To put right when one of them is needed.

## Open points, and where each lives
| Point | Where it lives |
|---|---|
| The three releases, and the two pictures that nobody tried in an app | rm-162 |
| Reply times, the company behind the mailbox, the link preview, the drawing of rm-103, the case for abp.sgit.ai | rm-162 |
| The reader's key on the hand-back page | rm-161, rm-168, and [work/try-reader](work/try-reader/) |
| "One job", version 7, on the hand-back page | rm-168 |
| The third card, /pictures in the menu, coding agents, Gemini and Copilot, a real phone and other browsers | rm-165 |
| The articles and the behaviour policies | rm-166 |
| "Just a chat", version 9 | rm-167 |
| The small menu | rm-37 |
| The seven older readings on abp.sgit.ai | rm-123, and [work/abp-list](work/abp-list/) |
| rm-4 data for Gmail and for Claude Code on the web, in the page of one behaviour policy | rm-29, and the hand-over |
| "Interview me" on a page, built again from a new starter picture | rm-31, and the hand-over |

## The seven gaps, and their answers
The answers are from cl-1.maestro (its outbox, points 13 to 18) and cl-2.rm.conductor, 31 December 2026.

1. **Who reads the private lane:** asked of Dinis, rm-162. Still open, and nothing of the old session is needed for it.
2. **The token of the lane:** nothing moves. cl-2.rm.evidence makes a new lane.
3. **drafts/rm.site:** goes into my licence. Until I have it, I change nothing there.
4. **Unpushed work:** none. Two browser tests that stood only in the old container are now in drafts/rm.site/tools/ (fdbb922). I ran both here. counter.cjs has two paths of the old container in its second line, and wants axe under its folder S: change them in a copy.
5. **The old key on the hand-back page:** I add mine first, in a commit with only that file. Then cl-2.infra retires the old one. Both in the release with the new lane.
6. **Security:** cl-1.security.semgrep goes on.
7. **The date:** if the releases are not live by midnight UTC, all are made again with the new date, and security reads them again.

**So I miss nothing from the session of cl-1.rm.site.** To archive it is not for me to do or to decide.
