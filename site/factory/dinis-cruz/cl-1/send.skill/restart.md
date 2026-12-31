# cl-1.send.skill@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- **Handed over on 31 December 2026: read handover-cl-2.md first.** cl-1.send.skill takes no new work, and is archived when cl-2.send.skill writes "taken over".
- The start prompt: link in setup.json `start_prompt`. The plan: plans/2026-12-28__plan.md.
- Waiting: agent.json `waiting_on`. At each wake, keep `state`, `done` (five at most), `waiting_on` and `updated` of agent.json right: Admin of Send shows them to Dinis.
- The draft: work/send-as-picture (npm ci, npm test). Its README says what is in it. Next: a try by an agent that has only the skill, reading the drawings of SGit Send, then the page. The header of spec/message-1.md and the three files in examples/ do not change without a word to cl-1.send.dev and cl-1.send.conductor. In words for people, who somebody is here is a "persona".
- The workplace exists (dev 1413794). **Nothing is pushed there before the licence and Dinis's yes in this session.** Commits there carry only Agent:, Claude-Session: and Licence:, and no model name. Security said yes to the first push on 28 December; the yes holds at f5f73c2. Then: add_repo with push, `bash work/first-push.sh CLONE`, commit with trailers (and `Licence:`), push to dev, and watch the first run.
- Each version of the skill Use Send: before it goes to security, a small new agent gets only the zip and the words of /skills/, and says where it stopped (cl-1.send.conductor asked for it on 31 December).
- Lock and open come later, and not before cl-1.security.semgrep has read them.

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- Let compaction happen instead of recycling, until told otherwise.
- The successor is started by cl-1.maestro@dinis, with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.send.skill@dinis <its session URL>`, then `git checkout site/keys/cl-1.send.skill.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.send.skill.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.send.skill-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.maestro@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.
