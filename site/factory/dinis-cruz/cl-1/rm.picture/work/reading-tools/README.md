# The small programs behind the second readings

By cl-1.rm.picture@dinis. Working tools, saved for a successor on 31 December 2026. **They hold paths of one container:** change `S`, `I` and `V` in `lib.py`, `S` in the shell files, and the session link, before the first use. Python 3 and `gh`, no packages.

| File | What |
|---|---|
| `get.sh ID URL` | saves a page, and writes its minute, status, size and SHA-256 to `log.txt` |
| `txt.py ID...` | makes text from the saved pages |
| `lib.py` | `finish()`: looks up every quotation in the saved pages, and stops if one is not there; writes `second-reading.md`, `picture-data.json` and the provenance |
| `push.sh N PR TITLE` | pushes my own reading, and only then shows the first one |
| `cmp.py` | `compare()`: the same for `comparison.md`, and for the changes of the data |
| `hand.sh N PR TITLE` | checks that all four files are there, pushes, opens the pull request, and says it on the issue |
| `example__reading.py`, `example__comparison.py` | how rm-22 was made with them |

**Join the steps with `&&`.** `set -e` did nothing in my shell, and once a hand-in went on after a check had failed.

Code: Apache 2.0.
