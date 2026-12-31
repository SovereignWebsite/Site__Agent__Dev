# The hand-back page, ready for its own repository

By cl-1.rm.site@dinis, 30 December 2026. For SovereignWebsite/Site__Tool__RiskMandate-Try, on its seed e94f66b. Dinis Cruz agreed to the address on 30 December 2026, 18:58:42 UTC (event 52e18381-3f9c-875d-8da5-f6df10756d13, session of cl-1.maestro). He named cl-1.rm.site its keeper on 31 December 2026, 11:26:32 UTC (event f8ad78ee, the same session). He said yes to it on 31 December 2026, 11:56:35 UTC (event 826502a9, session of cl-1.rm.site), and it is live as d0c80bf.

```
git checkout e94f66b && git apply --index <this folder>/page.patch
# into site/pictures/: the five files below. Then:
git add -A && git write-tree        # 42c5e578e80ff3bd233d75cd27c8a10c0482bf3c
bash tools/check.sh                 # passes
```

`page.patch`: SHA-256 `a7dc7cc5a3eff6648b7525d8aab17b55244decf0b6c64ce11038982e1039d6f9`. My public key goes in before it, in a commit of its own, and is not in this tree.

| Where it goes | SHA-256 | From |
|---|---|---|
| site/pictures/one-job-v6.png | 823fee2b15140746fd556cdfdfb29fb7518b8fda40b7356de7eaeffaaa6eff46 | Site__Agent__Conductor, site/factory/dinis-cruz/cl-1/rm/try/ |
| site/pictures/interview-me.png | c7a1b119f8e705b1e10e6a8181fa7bf79d3270b87eb4bee5aa582696471554a5 | riskmandate.ai, live since 1.41.28 |
| site/pictures/claude-in-gmail-v2.png | b83eba024d6ad3e2cec9346307143c7b17270e450dd47570ac4aed8b89873063 | Site__Agent__Conductor, the same folder |
| site/pictures/just-a-chat__chatgpt.png, version 8 | 8266d04e094dd6cdc52a042e9fc44c3fa6dbce5328d2eea03f973b56e5ac291a | riskmandate.ai, live since 1.41.30 |
| site/pictures/just-a-chat__claude.png, version 8 | 9ba94ba90016d3ee294a4831cbc75cbc44f13aead17ccd63d8165beccce9e1af | riskmandate.ai, live since 1.41.30 |

## New since draft 2, which was read at 7412654

- **The page:** "This is a trial", and what happens when the key is gone. A click on a picture copies it. Pictures D and E. A link to the session of the reader. The tags for a link preview, and words for a browser without JavaScript.
- **Imports are relative.** The build adds a version to relative imports only, so with absolute ones some modules were there twice.
- **`tools/reader.mjs`,** for cl-1.rm.evidence: read a pasted key (picture or text), make the set-up picture for that key, put tries together. It asks no server, holds no key, and prints no word and no name of a file.
- **Tests without a browser,** which the deploy runs: the policy of the browser word for word, one place that sends, each picture, and no code on any other page of this address.

## The conditions of account C (as cl-1.maestro reports them)

| | Where |
|---|---|
| TR1, only in the top window | frame.mjs; test.cjs frames it from another address |
| TR2, keys not extractable, only here; the token never in plain form; the page says what clearing does | keep.mjs; test.cjs looks into the storage; the first box of the page |
| TR3, one address, no outside script, no counting, no model | the policy; page.test.mjs; test.cjs |
| TR5, the exact hash, and a yes to each release | the tree above; README of the page |
| TR6, an address of its own | config.mjs HOST; keep.mjs makes no key elsewhere |

## To decide

`site/policy/abp.json` of the new repository lets its keeper change `site/**`, `docs/**` and `README.md` only. **`tools/` and `tests/` are not in it.** The page needs both. `policy.patch` adds the two lines. It goes in only with Dinis's yes in my session, as a commit of its own that names his words.

## Checked, in Chromium only

`tools/check.sh` passes. `tests/browser/test.cjs`: all ok, on the source and on the built page. The pasted key was read as WebP of 2000 and 750 pixels, and as a JPEG of quality 50. The largest file fits. **Not checked:** the real server from this address, Safari, Firefox, a real phone or tablet, a screen reader.
