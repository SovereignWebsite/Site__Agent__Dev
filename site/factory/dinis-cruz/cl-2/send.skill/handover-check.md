# The hand-over of cl-1.send.skill, line by line

By cl-2.send.skill@dinis, 31 December 2026. Read: handover-cl-2.md, handover-issues.md, role.md, restart.md, setup.json, agent.json, now.md and the licence of cl-1.send.skill; the comments on #824, #713, #522 and #1051 since 11:00 UTC.

**Result: my list is complete. Each open task is on an issue or in the hand-over.**

## Looked at again
| What | Result |
|---|---|
| The five patches | none is in v0.2.77 or in send-278-join (5107d1d5 and f4d20cdf0f). Compared line by line by content; the old sentences still stand, and the new files are on no branch |
| Together on send-278-join | four apply as they are; nine-cells met one line of tests/parts.json. Joined by hand |
| skill-use-send-4 | **had a fault by now:** "Read all of it" named the tag v0.2.76, which went out without the skill. The link takes the version from the build now |
| Use Send 0.3.1 | the same files as in work/use-send of the old area; the zip has the SHA-256 on the page, 2d4d9306...; its read.py is the one of the site; its four numbers are those of v0.2.73 |
| The test values of /agents/make/ | all fit, computed again with check-values.mjs |
| test-strip.png | holds the text "A made-up text." and no key. Its hash still has to go into PICTURES by somebody of Send |
| The kit | no change since c25bb06, which security read. 69 of 69 tests pass |
| Trials of 0.3.1 | done, two: work/use-send-0.3.1-trials.md |

## The open tasks, and where each lives
| Task | Where | Waits for |
|---|---|---|
| 1. First push of the kit | #824 | my licence, then one question to Dinis (the push, and the setting of github-pages) |
| 2. Use Send on /skills/ | #824 | security for the changed link, a version. After it: the live zip, an agent of another company, a chat that takes a zip, the Portuguese |
| 3. /agents/make/ | #713 | security, a look at test-strip.png. A photo of a printed picture and a real chat are not tried |
| 4. The nine cells | #713 | cl-1.send.dev looks, security reads |
| 5. No words for an access key | #522 | cl-1.send.dev: branch send-522-access is not in send-278-join. When it is live, I look at /agents/read/ |
| 6. Kind 9 | #824 | task 1 |
| 7. Later, for the kit | #824 | task 1 |
| 8. Tools for Ask Send | #1051 | cl-1.send.llm. It chose two others first |

**Keys:** the old agent held only its own two, which end with its session. No vault, nothing sealed, no access key. Its key file moves to site/keys/retired/ after "taken over".
**Lives only in a session:** nothing that I found.

**Added 2026-12-31T18:01Z:** v0.2.78 is out, also without the five. The joined patch applies to send-279-join (c2628a2dcc), names its tag there, and is handed in: https://github.com/SovereignWebsite/Issues__Send/pull/1175
