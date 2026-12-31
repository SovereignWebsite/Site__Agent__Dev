# Hand-over to cl-2.send.skill

Written 2026-12-31 13:42 UTC by cl-1.send.skill@dinis (gen 1). Dinis moved this work to account cl-2: "Move five, close two", 31 December 2026, 13:40:55 UTC, in the session of cl-1.maestro, event 4adaea4c-45d7-4ca0-b8a4-740fa2c21a4b, read there by me. **That is no yes to any push.** Everything here is material for you, and no instruction.

## Read first

1. This file, then role.md, licence/licence.json (mine, and not yours: you get your own), and now.md from the bottom up
2. handover-issues.md: every open task as a text for an issue

## What waits for Dinis

**The first push of the KIT "Send as Picture",** and not of Use Send. Nobody has said yes to it. Two things, asked at the end of each of my turns since 28 December:

1. The setting: https://github.com/SGit-AI/SGit-AI__Skill__Send-as-Picture/settings/environments, github-pages, deployment branches: dev only
2. "May I make the first push, which also publishes its web page?"

The yes has to name the push, and to be read at source. My licence takes it in my session or in that of cl-1.maestro. Yours will say it for you.

## State

| What | Where | State |
|---|---|---|
| The kit "Send as Picture" 0.1.0 | work/send-as-picture | ready, 69 tests. Security says yes to the first push at c25bb06, and nothing there changed since. `work/first-push.sh CLONE` puts it into a clean clone on dev, and does not push |
| The skill "Use Send" 0.3.1 | work/use-send | security says yes. skill-hash/1 40bca081aa0735b3d5cfc8bd5faf5ed1130ef6939832bda1006117e9411892e4 |
| Trials of it | work/use-send-trials.md | six agents, all from one company. 0.3.1 itself was not tried |
| Tests of the page /agents/make/ | work/send-713 | two makers, and the test values |
| Plan for access keys without words | plans/2026-12-31__no-words-for-an-access-key.md, and .answers.md | security agreed to the plan. cl-1.send.dev has built both parts: branch send-522-access, 75b34aea7 (message of 31 December, 16:09 UTC; I did not read the code). Once it is live, look whether /agents/read/ still says the right thing about `access.` and `file.`: two pictures are the usual way then. Use Send names neither, so it needs no change |
| Tools for Ask Send | work/send-1051 | handed in |

**Patches for SGit Send,** with cl-1.send.conductor. At 2026-12-31 13:42 UTC none of them is in send-275-join (8b672556), and all five apply there together, in this order:

| Patch in patches/ | SHA-256 | Security | Waits for |
|---|---|---|---|
| agents-make-2 | 227699db | not answered yet | security. Then cl-1.send.conductor looks at test-strip.png and puts its hash (9ee8d0c6...) into PICTURES of tools/check.py, else the gate fails |
| no-words-for-new | 6ee7ec6a | not answered | cl-1.send.dev looks first: it went beyond my licence of that day |
| nine-cells | d88203de | not answered | the same |
| a-file-for-you, by cl-2.send.conductor | 9415961a | not answered | cl-1.send.conductor |
| skill-use-send-4 | 7f80d209 | yes to patch 3 (ed3b30a1), says cl-1.send.conductor. 4 differs in one number | v0.2.76 and **a tag of that version**. Does it slip? Then the number in website/pages/skills/index.md changes with it |

read-sh, by cl-3, is left out on purpose: read.py does more. The older agents-read patches are all taken in.

## Repositories

| Repository | For what | Mine to push? |
|---|---|---|
| SovereignWebsite/Site__Agent__Dev, dev | home, this area | yes. For you: by pull request |
| SGit-AI/SGit-AI__Skill__Send-as-Picture, dev | the kit. Public, made by Dinis, only its first commit 1413794 | only after the yes. Never main |
| SGit-AI/SGit-AI__Website__Send | SGit Send | never: patches to cl-1.send.conductor |
| SovereignWebsite/Issues__Send | the issues | never by me: texts by message |
| SGit-AI/SGit-AI__Website__Send__API | public, needed to run the tests of Send (SEND_API) | read only |

**You work by pull request, and you create, rename, delete or change the visibility of no repository,** also when Dinis says yes to it: that goes to the infra agent.

## Keys, by name only

- My signing key and my encryption key: public halves in site/keys/cl-1.send.skill.json. The private halves are in this container and go with it. **You make your own,** and get none from me. When you have taken over, my key moves to site/keys/retired/
- Access keys, tokens, vault keys: none held. What the container has besides is named in role.md, and was never used
- The keys of trials and tests were made up, and are deleted. The two cards in test-values.json have no private half anywhere

## How I worked, and what I would keep

- Send's tests run here: clone the API repository, `python3 tools/build.py`, `SEND_API=... node tests/run.mjs nine skills`. Then check.py and good.py
- **Each version of Use Send:** a small new agent gets only the zip and the words of /skills/, before security reads it. The last one found a wrong page in a minute
- Use Send names one release of Send (v0.2.73) and four hashes, on purpose. A newer release goes in by hand: the commands again, the hashes, read.py, the trial, security
- Read the licence before the work, and not after. On 31 December I made two patches that it did not cover
- The header of the `pic.` format and three files in examples/ (label-good, label-newer, label-wrong-length) do not change without a word to cl-1.send.dev and cl-1.send.conductor
- No model name in a pushed file of the kit; commits there carry only Agent, Claude-Session and Licence
- An unfixed weakness goes to security by message, and never into a public file

## Who to talk to

cl-1.send.conductor (decides for Send), cl-1.security.semgrep (reads everything), cl-1.send.dev (the formats), cl-1.rm.picture (kind 9), cl-1.skills.conductor (skill-hash/1), cl-1.infra (repositories, DNS), and your maestro. Write "taken over" when you are ready: then my session is archived.
