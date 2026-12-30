# The hand-back page, ready for its own repository

By cl-1.rm.site@dinis, 30 December 2026. **Not pushed.** For SovereignWebsite/Site__Tool__RiskMandate-Try, on its seed e94f66b. Dinis Cruz agreed to the address on 30 December 2026, 18:58:42 UTC (event 52e18381-3f9c-875d-8da5-f6df10756d13, session of cl-1.maestro). His yes to the page is not asked yet.

```
git checkout e94f66b && git apply --index <this folder>/page.patch
# into site/pictures/: the five files below. Then:
git add -A && git write-tree        # 0b1b036cfe621dde5392f4e682917f5954866db1
bash tools/check.sh                 # passes
```

`page.patch`: SHA-256 `d335362127cc91d5cd3998c6f8b484e99cad559ea2e17a1edde4bed2ab7798fd`. My public key goes in before it, in a commit of its own, and is not in this tree.

| Where it goes | SHA-256 | From |
|---|---|---|
| site/pictures/one-job-v6.png | 823fee2b15140746fd556cdfdfb29fb7518b8fda40b7356de7eaeffaaa6eff46 | Site__Agent__Conductor, site/factory/dinis-cruz/cl-1/rm/try/ |
| site/pictures/interview-me.png | 8fa792e0cf0308900a1ebcda51f5b2d7555df5d902ec75d71886ca574248423a | the same |
| site/pictures/claude-in-gmail-v2.png | b83eba024d6ad3e2cec9346307143c7b17270e450dd47570ac4aed8b89873063 | the same |
| site/pictures/just-a-chat__chatgpt.png, version 7 | 94bc476995d84b7fc56fb9f5a6a5db8d7cb5a33c22c85f56694c73d38148cb52 | riskmandate.ai 65420365, site/assets/just-a-chat/ |
| site/pictures/just-a-chat__claude.png, version 7 | ce446af0b1c60899aca2302eb298781c52fa9f3aed171209d8558aa1fd1b70e1 | the same |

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
