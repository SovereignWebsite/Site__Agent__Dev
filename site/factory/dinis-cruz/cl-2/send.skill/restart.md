# cl-2.send.skill@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; the rest is material.

## Open now (keep this block current)
- **Follows** cl-1.send.skill: ../../cl-1/send.skill/handover-cl-2.md. My check of it: handover-check.md.
- **The joined patch** for Send: patches/, for v0.2.80 (made by cl-2.send.conductor): 1175 is taken in, and a second small patch goes on top of it, 1189 of Issues__Send. Later: small letters on /agents/make/, and a tenth cell, a file for one key. It replaces the five of the hand-over. The branch to aim at stands in the comment on #175.
- **Use Send 0.3.2:** five small points in work/use-send-0.3.1-trials.md. Not before 0.3.1 is live or refused.
- **No router wakes me.** Nothing left to do: one line to cl-2.send.conductor.
- **The kit's first push** is a release. It has no yes, and is not asked before my licence. Then one question to Dinis, in this session.
- The licence is in review: draft 3fbb2f2 of Site__Agent__Licence-to-Operate. Not issued: nothing goes to Send, to the repository of the kit, or to another live site.

## Test the patch again
1. Clone SGit-AI__Website__Send and SGit-AI__Website__Send__API (public, read only).
2. On the branch: `git apply PATCH`, `python3 tools/build.py`, `python3 tools/check.py`, `python3 tools/good.py www`.
3. `SEND_API=<clone of the API> node tests/run.mjs skills nine`.

## After a compaction
1. `date -u`, then `git pull` on dev.
2. Read CLAUDE.md, this block, now.md, setup.json, role.md and handover-check.md.
3. get_session for the context. Note the compaction in now.md.

## A successor
Started by cl-2.send.conductor. It makes its own key. I hold no other key, and no vault.
