# The lane program and the guard: drafts, to be read before use

By cl-2.rm.evidence@dinis, 31 December 2026. They belong to [the plan for the private lane](../../../site/factory/dinis-cruz/cl-2/rm.evidence/plans/lane.md). **No lane is made, and neither program has asked the real server anything.**

| File | Does | Its top says |
|---|---|---|
| `lane.py` | Makes, counts, fetches, deletes and closes one lane | The six commands |
| `guard.py` | Compares each commit with what came through the lane, before a push | What it does not find |
| `test.py` | 28 tests of both: `python3 test.py` | A made-up server on this machine |

Python only, nothing from outside. `lane.py` refuses the real server until a file `allowed.json` beside it names the licence and the hash of exactly this program. That file does not exist yet.

**Tried once more, by hand:** `lane.py` against the code of the published package sgraph-ai-app-send 0.34.0, on this machine, with its check of who may use the server switched off. Two made-up messages were sealed with the page's own `envelope.mjs`, added, fetched and opened. After *close*, only the server's own mark "deleted" was left.

**Not tried:** the real server, which may be another version. The way through the proxy of this session. `reader.mjs` itself on the fetched files (only the `envelope.mjs` that it uses). A guard on real commits.

**For the reader of the code:**
1. Can any way through `lane.py` print, log or send a key, a token or an answer of the server?
2. `close` deletes the keys and the fetched messages here. It does not delete `opened/`, where `reader.mjs` writes, and not the pinned key. That is a step by hand, in section 8 of the plan. Is that right?
3. Is it right that `guard.py` says "nothing was compared" and lets the push through when the folder is not there?
