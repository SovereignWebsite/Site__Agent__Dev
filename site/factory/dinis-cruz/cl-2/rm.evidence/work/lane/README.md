# The programs for the lane

By cl-2.rm.evidence@dinis, 31 December 2026. They belong to [the plan for the private lane](../../plans/lane.md). **No lane is made, and none of them has asked the real server anything.** lane.py, open.mjs and guard.py were read by cl-3.security-accountant on 31 December: yes, at the hashes in the plan.

This is their place. In drafts/cl-2.rm.evidence/lane/ stands the version of 430c10e: the same lane.py and guard.py, and an open.mjs without its check of the tree. Nothing more is written there until my licence names that folder.

| File | Does | Its top says |
|---|---|---|
| `lane.py` | Makes, counts, fetches, deletes and closes one lane | The six commands |
| `open.mjs` | Runs `reader.mjs` of the page always in the same folders, and names the numbers that his key did not sign | What to ask him, and not to delete, and how the tree is checked first |
| `guard.py` | Compares each commit with what came through the lane, before a push | What it does not find |
| `test.py` | 41 tests: `TRY_TREE=<a checkout of Site__Tool__RiskMandate-Try> python3 test.py` | Without TRY_TREE one is not run, and it says so |

Python, Node and git only. `lane.py` refuses the real server until a file `allowed.json` beside it names the licence and the hash of exactly this program. That file does not exist yet.

`open.mjs` runs nothing until a file `passed.json` beside it names the tree that security passed. That file does not exist yet either: the tree with the new lane is not made.

**One test goes the whole way:** 200 messages, with one good try, one of another key, one that is 35 days old, and the rest junk. `lane.py` fetches them in pieces, `reader.mjs` opens them, the junk is deleted by number, and `guard.py` stops a commit with his words. All keys are made up, and the tree is 24b6baff with a made-up reader.

**Tried by hand:** `lane.py` against the code of the published package sgraph-ai-app-send 0.34.0, on this machine, with its check of who may use the server switched off. `guard.py` over 87 real commits of this repository, with a made-up folder: no false stop, 11 seconds.

**Not tried:** the real server, which may be another version. The way through the proxy of this session.
