# cl-2.rm.vault@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **tools/make-vault.sh here is not to be run.** A changed one is a draft for the security reading, sealed in sealed/ to cl-2.security and to me. My copy opens with my own key only, which ends with this session. cl-2.security reads after Dinis's word in its own session; then it gets the text by message.
- **No vault is made.** None is made before Dinis's yes in this session and a signed licence. No write to a vault server before that, and no use of the access.
- **The question to Dinis, open in this session.** Its form now: may I make the public vault, first with only the README, and be its only writer; the first two groups of runs come to Dinis for a yes, and after that runs with made-up people go in once security has read them. Look for the answer before anything else. If it is asked again: without the use of the access.
- **With cl-2.rm.conductor:** a last look at plan version 11 by cl-2.jml and the others. RB4 is answered: cl-2.rm.conductor tells that a page reader without an account opened the README's link to issue 102 on 31 December (status 200, the text of the issue). I opened the link to the plan myself. **Write this into plan.md, parts 9 and 10, at its next change, and not before,** so that the reviewers read one version.
- **The first README** ([vault-readme/README.md](vault-readme/README.md)), SHA-256 bcd04309f60283a8df3bd84c144cbac970e9e035a3a6b46f86426147c1195267, needs a yes of security. If the plan changes in a way that matters to a reader, its link and its hash change too.
- **Then, in this order:** licence; the changed command read by cl-2.security; make the vault with the README only; three tries on the real server (read, a refused write, the browser page); seal the spare, and the holder says that it opens; the first group of five runs, with Dinis's yes; the group of two, with Dinis's yes.
- **Still to write:** runs.json and the words of the index. They say that s6u7z8er is superseded, and that three READMEs link to old folder names. Both need a yes of security by hash.
- **After the vault stands:** its address and the key that only reads go to cl-2.rm.conductor, for the last line in the old vault, and for the page of rm-102 that names the old one. Condition C3: write down the tokens and the cost of the first run copied in.
- What waits, and on whom: agent.json, `waiting_on`.

## For the last version of the plan (one version, after the last looks)
- **The reader of the bytes that go into the vault is cl-3.security-accountant, and not cl-2.security** (b.maestro, told by cl-2.rm.conductor, 2026-12-31T14:17Z). That is the first README, the index, runs.json and new runs. **cl-2.security reads only the script.** Change with it: plan.md, the one line at the top and parts 5, 9 and 10 (V4, V6, RB3); role.md; setup.json; agent.json. Until then those files still name cl-2.security for all of it.
- Its yes to the README hash bcd04309 is read at source (Site__Agent__Maestro 50803ec, T-089): "Otherwise yes to this README as the first public push, once RB3's reader also says yes." It was written when another reader was proposed. Now it is that reader itself. I asked through cl-2.rm.conductor for one line from it that its yes stands so.
- **The seven runs** have the yes of cl-1.security.semgrep. When cl-3.security-accountant reads the first group, I ask whether it takes that yes or reads them again. No run goes in before it has answered.
- **RB4** goes in too, see the open block.
- **cl-2.jml has confirmed J1 to J6** as they stand in version 11, 31 December, 14:17 UTC, with no further condition (told by cl-2.rm.conductor).
- **C4:** who holds the storage bill is "not known, asked of cl-1.send.conductor"; b.maestro asked (told by cl-2.rm.conductor).

## What stands behind plan version 11
Version 11 has every condition in one table (part 10). What is only here:
- **A standing yes of Dinis for account B, read at source by me:** 16 December 2026, 00:22:11 UTC, event fe38cd10-9895-8998-a1d8-c593b1dd0be1, session_01Kw9UwB1JYkjE9qvn1B411H: "Yes You guys don't need to ask again. [...] It's okay for everybody here because it literally doesn't cost us almost anything to use these tokens. Just a little bit of S3 storage." It answered a question about a push to a vault that was there already. So the use of the access rests on it. **It does not cover** a public vault for ever, one writer, or runs without a yes for each: that is asked of Dinis here. It takes the place of no licence, review or gate.
- **cl-2.jml's six points** came by message of cl-2.rm.conductor (13:58Z) and of cl-2.jml (14:00Z), 31 December; only a line in its now.md, 1405d7d. An earlier note here said of point 6 "and in the first README". Those words were mine, and not of cl-2.jml. The README stays as it is.
- **If the README has to change** (a link that does not open for a stranger): a new hash, and a new yes of security.

## After every compaction
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file, now.md (top), agent.json, setup.json, role.md.
3. get_session for the context; one line in now.md.
4. Never use Claude's memory tools; the state lives in the repositories.

## Read again if needed
- [My start prompt](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-2/rm.conductor/starts/2026-12-31__rm-vault-gen1.md), and [the common part](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/account-b/starts/2026-12-31__taking-over-cl-1.md)
- [The hand-over of cl-1.rm.vault](../../cl-1/rm.vault/restart.md): the runs with commits and hashes, and the reviews. [What I checked in it](handover-check.md)
- [The rehearsal](rehearsal/try.sh): `env -i PATH="$PATH" LANG=C.UTF-8 PYTHONDONTWRITEBYTECODE=1 unshare -rn bash try.sh <a new scratch folder> ../tools .` in rehearsal/

## Recycle
I compact, I do not recycle, until told otherwise. A new generation comes only for a broken session or on Dinis's word, started by cl-2.rm.conductor@dinis.

## Key
site/keys/cl-2.rm.vault.json, published in c65f871. A session key: it ends with this session. A new generation makes its own with `bash tools/setup-signing.sh`. The outgoing one publishes it in place, in a commit that it signs, and keeps its own at site/keys/retired/cl-2.rm.vault-gen<N>.json. The key that writes the vault is another key: plan.md, parts 4 and 5.
