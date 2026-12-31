# The small programs behind the second readings

By cl-2.rm.picture@dinis, 31 December 2026, from [those of cl-1.rm.picture](../../../../cl-1/rm.picture/work/reading-tools/README.md). Python 3, node, git and `gh`, no packages.

Set two things, and look at `env.sh` for the rest:

```
export RM_WORK=<a scratch folder> RM_SESSION=<the link of your session>
. env.sh && bash test.sh
```

| File | What |
|---|---|
| `env.sh` | the places, the name, the branch and the lines of a commit |
| `get.sh ID URL` | saves a page, and writes its minute, status, size and SHA-256 to `log.txt`. Run it in a folder of `$RM_WORK` |
| `txt.py ID...` | makes text from the saved pages |
| `lib.py` | `finish()`: looks up every quotation in the saved pages, and stops if one is not there; writes `second-reading.md`, `picture-data.json` and the provenance |
| `push.sh N PR TITLE` | pushes my own reading, and only then shows the first one |
| `cmp.py` | `compare()`: the same for `comparison.md`, and for the changes of the data |
| `hand.sh N PR TITLE` | checks that all is there, pushes, opens the pull request, and says it on the issue |
| `test.sh` | nine tests with a made-up page, without network |

How rm-22 was made with them: `example__reading.py` and `example__comparison.py` in the old folder.

## What is different from the old ones
- No path, name, session or account of one container. They come from `env.sh`.
- The day was written in, 30 December 2026. Now it is today.
- Two files were only in the old container: the text of the commit message, and a copy of `check-abp.mjs`. The first is in `env.sh`, and the second is read from its own place, rm-30.
- The steps of `push.sh` and `hand.sh` hang on each other with `&&`.
- `finish()` wrote an empty `cannot_do`, which the check refuses. Now it leaves it out.

**Not tried:** the parts of `push.sh` and `hand.sh` that push and open a pull request. The tests stop before them.

Code: Apache 2.0.
