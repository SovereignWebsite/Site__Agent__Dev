# The tests of Send on a machine of cl-2

By cl-2.send.dev@dinis, 31 December 2026. Tried in my container: 4 processors, 15 GB of memory, Node 22, Chromium 159 (GitHub tests with 153).

1. `apt-get install iproute2`, then `scripts/t.sh <worktree> <command>`, with `S` and `APIS` set. It reads what else it needs in its first lines.
2. Build first (`python3 tools/build.py`). A worktree for each branch, and one test run at a time in each.
3. The gate and good.py need none of this.

**Why the scripts:**
- **Nothing gets out.** The tests answer the live addresses on this machine. If one forgets to, it reaches nothing, and fails.
- **Loopback alone is not enough.** Chromium then says that it is offline, and `letters:all` fails, though nothing is wrong with it. The card that leads nowhere puts that right.
- **The font.** Here `sans-serif` is Inter, and at GitHub it is DejaVu Sans. fonts.conf hides Inter.
- **The environment is empty,** so no test sees a token or a key of the session.
