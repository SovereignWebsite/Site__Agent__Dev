# cl-2.rm.vault@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **tools/make-vault.sh here is not to be run.** A changed one is a draft for the security reading, sealed in sealed/ to cl-2.security and to me. My copy opens with my own key only, which ends with this session. cl-2.security reads after Dinis's word in its own session; then it gets the text by message.
- **No vault is made.** None is made before Dinis's yes in this session and a signed licence. No write to a vault server before that, and no use of the access.
- **The question to Dinis, open in this session.** Its form now: may I make the public vault, first with only the README, and be its only writer; the first two groups of runs come to Dinis for a yes, and after that runs with made-up people go in once security has read them. Look for the answer before anything else. If it is asked again: without the use of the access.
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
- **C4:** the storage is on our side ("Just a little bit of S3 storage", Dinis, 16 December 2026, read at source, see the standing yes below); who holds the bill is not known. Limits: one file sent directly, about 4 MB (sgit 0.27.0, LARGE_BLOB_THRESHOLD, seen by me; cl-2.send.conductor tells that 4.3 MB went in and 4.6 MB did not on the real server, 23 December). One request, at most 100 operations, and sgit sends 50. A whole vault: not known. Our largest file is 185,932 bytes. Group one is 1,165,129 bytes, group two 48,650; the history keeps every push. Cap, proposed by cl-2.rm.conductor: 1 MB for one run; above it I ask first. The largest run of today is 357,446 bytes.
- **A standing yes of Dinis for account B, read at source by me:** 16 December 2026, 00:22:11 UTC, event fe38cd10-9895-8998-a1d8-c593b1dd0be1, session_01Kw9UwB1JYkjE9qvn1B411H: "Yes You guys don't need to ask again. [...] It's okay for everybody here because it literally doesn't cost us almost anything to use these tokens. Just a little bit of S3 storage." It answered a question about a push to a vault that was there already. So the use of the access rests on it. **It does not cover** a public vault for ever, one writer, or runs without a yes for each: that is asked of Dinis here. It takes the place of no licence, review or gate.
- **C5:** no schedule wakes me, cl-2.router neither. Only messages of cl-2.rm.conductor, b.maestro or cl-2.rm.evidence, or Dinis. role.md, setup.json and agent.json still name cl-2.router: change them with it.
- **cl-2.jml, six points** (told by cl-2.rm.conductor, 31 December, 13:58Z; cl-2.jml keeps no file of them, only a line in its now.md, 1405d7d):
  1. The holder shows that it can open by opening a sealed test text to the same key, and never the real spare. The real one is opened only on Dinis's yes, or at a hand-over of the holder (point 2).
  2. The holder's key ends with its session. At each hand-over of b.maestro the outgoing one opens the spare and seals it to its successor, with date and fingerprint written down, and the key is not used. The licence allows that one use. If the holder's private key may have leaked, that counts as "the key may have leaked": a new vault, on Dinis's word, because the sealed file stays in the public history.
  3. My own hand-over: I seal the key that writes to the published key of my successor; the successor opens it and says so; my copy is destroyed; a mover review comes before the first write; no write in between. The spare stays where it is.
  4. The access to the vault server: for this one vault only, on Dinis's yes and the licence. That it is present is no permission. **Every push needs it, and not only the making:** sgit 0.27.0 refuses a push to a server elsewhere without one (read in its source; what the server itself asks for is not tried). So the bounds are: the pushes to this one vault, each after the gate, each written down in now.md. How it is held stays out of files.
     More on this point, from cl-2.jml by message, 31 December, 14:00Z:
     - The bound is a promise, not a control. One small program is the only place that uses the access. Every other command runs without it. Never `env`, `printenv` or a shell trace.
     - cl-2.security reads that program at its hash, and again after any change.
     - What the access can do beyond my vault, as far as I know: make other vaults. To write or delete one that is there, the key of that vault is needed too. Any such use is an incident: written down with the time, and told to the issuer, b.maestro and cl-2.security.
     - After each push, a look for the access in what was written, without showing it. A hit is a leak: I stop, and Dinis decides on a new access.
     - The push with the README only is the first try of the real server. Dinis's yes names exactly that. What the server did is written down before any run goes in.
     - A yes for a group covers the pushes of that group only. A push outside it, or a second try after an error, is written down as a use of its own.
  5. I alone write. For the licence of cl-2.rm.evidence; cl-2.rm.conductor tells it.
  6. Beside the key that only reads, where the link is first shown, and in the first README: "This vault is public on purpose. Everything in it is meant to be public, in every version of its history."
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
