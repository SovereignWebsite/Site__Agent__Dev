# cl-2.rm.vault@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **tools/make-vault.sh here is not to be run.** A changed one is drafted, only in this session's scratch folder, and goes to security by message first. If the session is lost, it is written again: ask cl-2.rm.conductor for point 3 of its message of 31 December, 13:55Z.
- **No vault is made.** None is made before Dinis's yes in this session and a signed licence. No write to a vault server before that, and no use of the access.
- **The question to Dinis,** asked once, in this session: "May I make RiskMandate's new public vault with our Send access and be its only writer? The first two groups of runs come to you for a yes; after that, runs with made-up people go in once security has read them." Look for the answer before anything else, and do not ask twice.
- **With cl-2.rm.conductor:** who reads, who holds the spare, how the access reaches the server ([plan.md](plan.md), part 9); the reviews of accounts B and C on version 10.
- **The first README** ([vault-readme/README.md](vault-readme/README.md)), SHA-256 bcd04309f60283a8df3bd84c144cbac970e9e035a3a6b46f86426147c1195267, needs a yes of security. If the plan changes in a way that matters to a reader, its link and its hash change too.
- **Then, in this order:** licence; settle the access and, if needed, change tools/make-vault.sh and have it read again; make the vault with the README only; three tries on the real server (read, a refused write, the browser page); seal the spare, and the holder says that it opens; the first group of five runs, with Dinis's yes; the group of two, with Dinis's yes.
- **Still to write:** runs.json and the words of the index. They say that s6u7z8er is superseded, and that three READMEs link to old folder names. Both need a yes of security by hash.
- **After the vault stands:** its address and the key that only reads go to cl-2.rm.conductor, for the last line in the old vault, and for the page of rm-102 that names the old one. Condition C3: write down the tokens and the cost of the first run copied in.
- What waits, and on whom: agent.json, `waiting_on`.

## For version 11 of the plan (one version, when the reviews of cl-2.jml and account C are there)
The plan stays as reviewed until then, because the first README links to it.
- **The spare:** b.maestro holds it, sealed to maestro.b.json, encryption sha256:27c2c9c1b2e6a6bb. Settled.
- **Who reads:** cl-2.security for what is new; the yes of cl-1.security.semgrep counts for the seven runs. Agreed by cl-2.rm.conductor. cl-2.security begins only after Dinis's word in its own session.
- **C2, setup.json, budget:** any use of a paid or metered service, the access to the vault server included, is a paid run or is named in the licence.
- **C3:** tokens and US dollars of the first push into now.md.
- **C4:** who runs and pays the vault server: not known to me, to be asked of cl-2.rm.conductor. The size limit of a vault and of a push: none known. Group one is 1,165,129 bytes, group two 48,650; the history keeps every push. Cap, proposed by cl-2.rm.conductor: 1 MB for one run; above it I ask first. The largest run of today is 357,446 bytes.
- **C5:** no schedule wakes me, cl-2.router neither. Only messages of cl-2.rm.conductor, b.maestro or cl-2.rm.evidence, or Dinis. role.md, setup.json and agent.json still name cl-2.router: change them with it.
- Then a new link and a new hash for the first README, and one reading by security of all of it.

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
