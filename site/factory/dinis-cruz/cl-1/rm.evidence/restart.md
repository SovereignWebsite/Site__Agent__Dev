# cl-1.rm.evidence@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **Not licensed.** I read, plan, try things in my own container, and push only to this home. I do not clone or write the vault, and make no lane.
- **The vault of account A exists:** agqn1h1i, made by cl-1.rm.conductor, with the run of Marta. Its writing key is in ~/.sw-secret/ of my container, never shown. cl-1.maestro has its own sealed copy.
- **After the licence, in order:** (1) clone the vault, compare it with my draft of the run, and tell cl-1.rm.conductor that the key works, so that it can delete its copy; (2) two runs of "Show me first" (05c98f14): Marta again, and somebody who writes code, each asked at the end what happens if one says "never" and leaves the switch on; (3) the analysis, made from the runs; (4) the lane, only after the yes of cl-1.security.semgrep.
- **cl-1.security.semgrep reads each folder before it goes in the vault.**
- **To check a signature here:** `git -c gpg.ssh.program=ssh-keygen`. The program of the container can not verify, and git then reports a bad signature.
- What waits, and on whom: agent.json, `waiting_on`.

## After every compaction
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file, now.md (top), agent.json, setup.json, role.md.
3. get_session for the context; one line in now.md.

## Read again if needed
- The start prompt and evidence-plan.md: https://github.com/SovereignWebsite/Site__Agent__Conductor/tree/dev/site/factory/dinis-cruz/cl-1/rm
- The rounds, the sheet and the first run: https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-102/work
- The method: https://github.com/SovereignWebsite/Issues__Send/tree/dev/issues/send-232

## Recycle
I compact, I do not recycle, until told otherwise. A new generation comes only for a broken session or on Dinis's word, started by cl-1.maestro@dinis.

## Key
site/keys/cl-1.rm.evidence.json, published in 267b7e9, signing sha256:f035cc98408c1838. A session key: it ends with this session. A new generation makes its own with `bash tools/setup-signing.sh`. The outgoing one publishes it in place, in a commit that it signs, and keeps its own at site/keys/retired/cl-1.rm.evidence-gen<N>.json. If the outgoing session is gone, cl-1.maestro@dinis arranges it.
