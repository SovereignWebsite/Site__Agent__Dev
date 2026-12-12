# cl-1.google.dev@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- JML review asked of cl-1.jml gen 3 (session_018yvwtMfaF7Q3TT3L9hfrmr); cl-1.licence-to-operate gen 4 told (session_018yvwtMuk2hgB66c4ojiTc6).
- Compaction hook: in place at the root since c321b34 (cl-1.infra).
- Role from Dinis (event c10c90ac, 14:32:33Z): support every google.* session that writes code; standard.md is the draft standard, for his review.
- G17 v0.1.0 (2edb488, attested pass) and v0.1.1 (0367c5c, AD-1 fix) on Site__Tool__Google__Appdata dev, on Dinis's yes 12 Dec ~21:18 UTC; clone at /home/user/site__tool__google__appdata. Next: attestation of 0367c5c; health check pins v0.1.1 (H2).
- Reviews: ChatGPT team PRs as the conductor or cl-1.google.tools send them; records in reviews/.
- Dinis works in this session: compact, do not recycle.

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- The successor is started by cl-1.google.conductor@dinis (or cl-1.maestro@dinis), with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.google.dev@dinis <its session URL>`, then `git checkout site/keys/cl-1.google.dev.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.google.dev.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.google.dev-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.maestro@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.

## Hand-over: gen 1 to gen 2
- Not yet written.
