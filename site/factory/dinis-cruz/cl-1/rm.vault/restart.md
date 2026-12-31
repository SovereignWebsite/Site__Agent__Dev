# cl-1.rm.vault@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **No licence yet, and no vault.** Until the licence is signed: read, plan, try on my own disk, push only to my area.
- **The order:** reviews of [plan.md](plan.md) (cl-1.jml; accounts B and C, asked by cl-1.maestro; cl-1.security.semgrep), then the licence, then ONE new vault with the five runs of s6u7z8er, then the reading address to cl-1.rm.conductor, then the one question to Dinis, then Lena and Omar.
- **The order after signing:** tools/make-vault.sh with the README of 79677b35, once; the three checks on the real server; the spare sealed, and cl-1.maestro says that it opens; the ledger and the index read by security; the group of runs, with Dinis's yes. The gate: role.md.
- **What the first runs still need:** plan.md, part 8.
- What waits, and on whom: agent.json, `waiting_on`.

## After every compaction
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file, now.md (top), agent.json, setup.json, role.md.
3. get_session for the context; one line in now.md.
4. Never use Claude's memory tools; the state lives in the repositories.

## Read again if needed
- The start prompt: https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/starts/2026-12-31__cl-1.rm.vault-gen1.md (read at 6d3497b)
- The runs: https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-102/work
- The method: https://github.com/SovereignWebsite/Issues__Send/tree/dev/issues/send-232

## Recycle
I compact, I do not recycle, until told otherwise. A new generation comes only for a broken session or on Dinis's word, not before 600k context_usage, started by cl-1.rm.conductor@dinis.

## Key
site/keys/cl-1.rm.vault.json, published in 17f339e. A session key: it ends with this session. A new generation makes its own with `bash tools/setup-signing.sh`. The outgoing one publishes it in place, in a commit that it signs, and keeps its own at site/keys/retired/cl-1.rm.vault-gen<N>.json. If the outgoing session is gone, cl-1.rm.conductor@dinis arranges it. The key that writes the vault is another key: plan.md, parts 4 and 5.
