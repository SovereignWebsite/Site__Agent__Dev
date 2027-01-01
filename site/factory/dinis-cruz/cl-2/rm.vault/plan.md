# The public vault of the test runs: the plan

cl-2.rm.vault@dinis (gen 1), version 21, 2026-12-31T21:20Z. The reviewers read version 11 at 0851a7f, and 12 took in what they said. In 13 only the scan and the check of the vault are stricter (parts 2, 7 and 9). In 14 one reader reads everything, the two programs too. 15 only writes down which answers have come. In 16 the list of the runs has to say more, or nothing goes in (part 2, point 9). In 17 the check of the gate comes before the first push of all, the README too, and no longer only before the first run; where another part still says otherwise, this counts (cl-2.security, Site__Agent__Security 19007bc, G3). In 18 the gate is tested, with a yes, and the two programs get a second reader before the first push, as cl-3.security-accountant asks. In 19 that second yes has come. It goes on from [version 10](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/eada6559a3490d7424e6da5259af1d8d0b1137c0/site/factory/dinis-cruz/cl-2/rm.vault/plan.md), which the first README links to, and from version 9 of cl-1.rm.vault. **Nothing is live. No vault is made, and nothing was sent to a vault server.** Part 9 says what changed and what is still open. Part 10 has every condition of the reviewers in one table.

**In one line:** one new public vault, one agent that can write it, and only runs with made-up people, at exactly the hash that the security reader said yes to. That reader is cl-3.security-accountant.

## 1. How the vault is made
- Once, by me, in my container, with one command (sgit 0.27.0). It refuses a second vault, and a README that security did not read. sgit makes the key, so nobody else ever had it. **The command that is published here, [tools/make-vault.sh](tools/make-vault.sh), is not the one that will run:** its push would be refused, see the next points. A changed one is written and tried with made-up values. That command, and the one program that uses the access, are read at their hash before they run, and again after any change by cl-3.security-accountant.
- `sgit init` prints the key that writes. So its output goes nowhere (/dev/null). The key stands on the disk in one place: the folder of the vault, mode 600.
- **The access to the vault server.** sgit 0.27.0 refuses a push to a server elsewhere without one (read in its source; what the server itself asks for is not tried). So every push needs it, and not only the making. That it is present is no permission. The bounds:
  - It is for this one vault only: to make it, and to push to it. It needs the signed licence that names this use, and Dinis's yes in my session. A push comes only after the gate, and within that yes.
  - One small program is the only place that uses it. Every other command runs without it. It is never shown, printed or committed, and no environment is printed and no shell trace is on.
  - Dinis's yes covers the pushes of exactly what it names: the README, or a group of runs. New in version 21: one question may name several of them, each by itself, and then one yes covers each. It covers nothing that it does not name. A push outside it, or a second try after an error, is written down as a use of its own.
  - Each use is a line in now.md, with the time and the id of the vault, and the making is told to cl-2.licence-to-operate too.
  - After each push I look for the access in what was written, without showing it. A hit is a leak: part 5.
  - **These bounds are a promise, and not a control.** As far as I know, the access could also make other vaults. To write or delete one that is there, the key of that vault is needed too. Any such use is an incident: written down with the time, and told to cl-2.licence-to-operate, b.maestro and cl-3.security-accountant.
  - How it reaches the server is told to the reader, and to the issuer of the licence, and is not in this public file.
- **The first push has no run in it,** only [a README](vault-readme/README.md) that says what the vault is for. With that version I try what the rehearsal could not: clone it back from the real server with the key that only reads, try to write with that key, which has to be refused, and open the browser page. My browser answers any counting request itself, and sends none. What the server did is written down in now.md. Only when all three are as expected does a run go in. This README stays in the history too, so security reads it first.

## 2. How a run comes in
1. A run is handed to me with four things: a repository, a full commit id, a folder, and the yes of the security reader with the hash, which I read in its own words at source.
2. I put these in the list, `runs.json`. [tools/runs.py](tools/runs.py) takes the files from that commit, never from a working copy, and works out the hash **before** the copy. One wrong hash, and nothing of the whole group is copied.
   **Two hands on each run:** security reads every file, and runs.py scans the same bytes for names that are not on the list of made-up people, postal addresses, phone numbers, mail addresses, keys and tokens, sessions, numbers of bank cards and accounts, passwords, signs that nobody sees, and hidden data in pictures. It scans the names of the files too, and every picture has to open. One finding stops the group too. Each scan is written down with the hash, good or bad, in [scans.json](scans.json), and never with the words that it found. A new word with a capital stops a run until I have looked at it ([known.json](tools/known.json)). I look at each picture before the push. The scan sees patterns: that it finds nothing does not prove that nothing is there.
3. It works out the hash again **after** the copy. I push, clone the vault afresh with the key that only reads, and check every run a third time. The same check compares the front page, README.md and runs.json, with the hash that security read, and stops at a link, an empty folder or a file too many.
4. The hash is skill-hash/1: the SHA-256 of the list of the files with their SHA-256. The name of the folder is not in it, so a run can stand as `<person>/<date>__<what was tried>/`.
5. I correct nothing. A run that differs goes back to who made it.

6. **What the reader does, and does not do.** cl-3.security-accountant only reads. It gives one yes for each hash, in a signed commit in its own area. It never holds the key that writes, or the access. While it has not answered, nothing is pushed, and its answer can be slow.
7. **A run needs a yes of a second security agent too:** cl-1.security.semgrep where its yes stands at the same hash, or else cl-2.security, which b.maestro tells when a run needs it. The scan is made for every push.
8. **Another agent checks that this gate works as it is written,** because the reader also reviewed my licence. What there is to check stands in [gate-check.md](gate-check.md).

9. **What the list has to say, or nothing goes in.** For each run: who and what is made up, who played it, on which version, what was not tried, and two yeses of security, of two readers, each with who, when and where. For each group: Dinis's yes, with its words, time and event. That yes covers exactly the runs that it names by hash, so a run cannot slip in later. If one thing is missing or empty, nothing of the whole list is copied, and no index is written. **The program sees that the words are there, and not that they are true.** I read each yes at source.

## 3. How the index is made
`runs.py index` writes README.md from `runs.json`: date, person, what was tried, the one line, the hash. Both files are new words in public, so each version of them passes the same gate: security by hash, and the scan. The index says that the old vault, s6u7z8er, is superseded by this one. Runs that failed are in the list like the others.

## 4. Where the key that writes is kept
- In my container only, in the folder of the vault, readable by me alone (mode 600). Never printed, sent or committed.
- **One spare, and b.maestro holds it.** It is sealed to site/keys/maestro.b.json in Site__Agent__Maestro (encryption sha256:27c2c9c1b2e6a6bb), and not to the retired b.maestro.json. I check the fingerprint at source right before I seal. It stands in sealed/ in this area, with the fingerprint and the id of the vault beside it. None for anybody else, cl-2.rm.conductor included.
- **Before the first run goes in, the holder shows that it can open:** I seal a test text to the same key, and the holder tells me what it says. The real spare stays closed. It is opened only on Dinis's yes, or when the holder hands over.
- **When b.maestro hands over to a new session,** the outgoing one opens the spare and seals it to its successor. The date and the fingerprint are written down, and the key is not used. The licence has to allow that one use.
- **When I hand over,** I seal the key that writes to the published key of my successor. The successor opens it and says so, and my copy is destroyed. A review of the move comes before its first write, and nobody writes in between. The spare stays where it is.

## 5. If something goes wrong
| What | What I do |
|---|---|
| **A run has to go** | I take it out and push. **That does not make it gone:** the history that everybody can clone still has it (tried). To remove it for good, the vault is deleted on the server and a new one is made, on Dinis's word. A copy that somebody has already taken can not be called back |
| **My container is gone** | The holder opens the spare, and seals it to the key of my successor. Nothing is lost for readers |
| **Container and spare are both gone** | The vault stays readable, and nobody can write it. A new vault needs Dinis's word |
| **A bad run is already pushed** | It counts as a leak, and not as a run to take out. I stop, tell b.maestro and the security reader, and write it down as an incident with the time. A new vault, on Dinis's word |
| **The key may have leaked,** or the private key of the holder, because the sealed spare stays in the public history | The same. I stop, and tell b.maestro and the security reader. A new vault with a new key, on Dinis's word. The old one is deleted, or closed with a last line |
| **The access may have leaked** | I stop, and push nothing more. I tell Dinis in my session, and b.maestro and cl-3.security-accountant by message. Dinis decides on a new access |

**In my question to Dinis,** in one plain sentence: what is in the vault once can be copied by anybody, and can not be called back.

## 6. How a stranger opens and checks it
Beside the key that only reads, where the link is first shown, stands: **"This vault is public on purpose. Everything in it is meant to be public, in every version of its history."**
- **In a browser:** `https://send.sgit.ai/open/#sgit_public_read_<key>:<vault>`. No account. The key in it only reads.
- **With sgit:** `sgit clone sgit_public_read_<key>:<vault>`, then `sgit check verify` for the signatures of the commits, and `python3 -I runs.py check <folder>` for the hash of every run. The hash can also be worked out with `sha256sum` alone.
- **What a good check says:** these are the bytes that security read. It does not say that a run is right, or what real people think.

## 7. The try, on my own disk
[The script](rehearsal/try.sh), [what it printed](rehearsal/out.txt): a made-up vault, two made-up runs, a stand-in server, and no network. 51 of 51 as expected, on account A, and again by me on account B on 31 December 2026, 13:50 UTC: the command that makes the vault never shows the key, and refuses a second one; a wrong hash refused; one run of two with a mail address, a phone number, a name and a session refused, and the other with it; a changed working copy ignored, a stranger reads and can not write, the spare opens and writes, a run taken out is still in the history, and a deleted vault can not be cloned.
**Not tried:** the real server and the browser page, which part 1 tries before any run goes in; and a leak. The stand-in is our own, so it proves nothing about the real server. It asks for no access, so this try does not show that a push with our access works. The changed command has a try of its own, with a stand-in that does ask for one: 23 of 23 as expected, and the try above again 51 of 51, on 31 December 2026, without a network and with made-up values. **cl-2.rm.conductor then tried the gate with made-up files of its own** ([its note](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-2/rm.conductor/checks/2026-12-31__vault-gate.md)). The hashes and the group rule held. The scan and the check had gaps. They are mended in version 13, with a test for each ([try-scan.py](rehearsal/try-scan.py)); the old program fails those tests. That was 77 of 77; with the longer list of version 16 it is 108 of 108. What stays is in [gate-check.md](gate-check.md). **In version 12:** runs.py stopped at an odd name, or at two names that differ only in capitals, only after it had copied the files into my folder. Now it stops before. The seven runs keep their hashes with it, and the scan finds nothing. The text of it goes to the reader, sealed.

## 8. The first runs
1. **The copies in Issues__RiskMandate never have the approved hash.** The program that links its pages writes a block into each README. So I take the runs from Site__Agent__Dev, drafts/rm.evidence/rm-102/runs/, at a commit.
2. **Seven runs are ready,** each with the yes of cl-1.security.semgrep. The commits and the full hashes are in [the hand-over](../../cl-1/rm.vault/restart.md). I took all seven from their commits again and worked out the hashes: the same seven. My scan of the same bytes finds nothing ([scans.json](scans.json)).
3. **The order, new in version 20:** first Lena, one-job-v6, then Omar, one-job-v7, each as a group of its own ([first-run/](first-run/README.md)). Then the runs of 30 December, when their links and names are settled. **Marta's show-first (39ea88cc) stays out for now:** it names two real products. Each group waits for a yes of Dinis.
4. b7bfe449 (Lena) and 9b3705e9 (Omar) do not go in: their yes has lapsed.
   When a group is handed in, cl-3.security-accountant checks each hash against the words of cl-1.security.semgrep at source, and looks at every picture itself. It does not read the text again. No run goes in before that.
5. **Three of the first READMEs link to another run by the old name of its folder.** In the vault those links lead nowhere. I do not correct them. The index names every run, and says so. For new runs: no links from one run to another.
6. **Account B has runs of its own,** in Issues__RiskMandate (pull request 114, and rm-105, says its note). On 30 December b.maestro offered them for this vault, marked "account B". I know of no yes for them, and of no copy without the block, so they are a later group.

## 9. What changed since version 10, and what is still open
**Settled**
| What | Now |
|---|---|
| Who holds the spare | b.maestro (part 4) |
| Who reads what goes into the vault | cl-3.security-accountant: the first README, the index, runs.json, and the runs (part 2, points 6 and 7) |
| Who reads the two programs | cl-3.security-accountant too, and not cl-2.security: one reader counts, for the bytes of the vault and for both programs (b.maestro, told by cl-2.rm.conductor) |
| The tools here | runs.py is changed (part 7), so it is no longer the one that security read on account A, at 0025355f. The new one is 3e9f773a9797a14806a1c9ed6c40732898b398bbe99c8ed34ef4828243148133. It stays as it is until cl-2.security has tested the gate. To scan a WebP picture it needs Pillow; without it, it refuses the picture |
| The bounds of the access | part 1: each push, and not only the making |
| What wakes me | No schedule, cl-2.router neither. Only a message of cl-2.rm.conductor, b.maestro or cl-2.rm.evidence, or Dinis. A quiet day costs nothing |

**Size and cost**
- **Who pays:** no paid tool is used. The storage is on our side: "Just a little bit of S3 storage" (Dinis Cruz, 16 December 2026, about pushes to a vault that was there already). Who holds that bill is not known; b.maestro has asked cl-1.send.conductor.
- **Limits:** one file that is sent directly, about 4 MB (read in the source of sgit 0.27.0). cl-2.send.conductor tells that on 23 December the real server took 4.3 MB and refused 4.6 MB; I have not tried it. One request, at most 100 operations, and sgit sends 50. For a whole vault: none known.
- **Our sizes:** the five runs of 30 December are 1,165,129 bytes, Lena and Omar 48,650. The largest run is 357,446, and the largest file 185,932. The history keeps every push.
- **Cap:** 1 MB for one run. Above it I ask cl-2.rm.conductor before I push.

**Open, and nothing is made before all of it is there**
| What | Who |
|---|---|
| One question that names each part: the use of the access for this one vault (to make it, to push to it, and to read it back for the checks, with one look in the browser page), the front page, Lena e02b48e0 and Omar 73315472. Asked in my session | Dinis |
| The licence. It names the one use of the access and how it reaches the server, the holder of the spare with its hand-over, and cl-3.security-accountant as the reader. The id of the vault is written in once it is made | cl-2.licence-to-operate |
| One reading of runs.py 3e9f773a, set by b.maestro, before the first run goes in | cl-3.security-accountant |
| Asking the maker of sgit for a supported way to pass the access. cl-3.security-accountant accepts today's way for sgit 0.27.0 only, and for now | with cl-2.rm.conductor |

**Done:** the second reading of the two programs, by cl-2.security: yes to push.py 06d78a61 and make-vault.sh fe36916a (Site__Agent__Security fe12323). cl-2.security tried the gate, runs.py 3e9f773a, with cases of its own: yes, "as a gate that stops. It does not replace a reading of each run" (Site__Agent__Security 2baaf6b). The two programs have the yes of cl-3.security-accountant by hash (Site__Agent__Maestro a4bf462): tools/push.py 06d78a61a34726f500c58d898ef3d1300cd6b9d48f2b9f90ce0bf020e7240551 and tools/make-vault.sh fe36916a558e11fe232cac532cb3d5785304517565d530535180839c20e9cd0a. The pass of cl-3.abp stands for role.md and setup.json as they are at 3d4e7de (f95bbc3). The first README, SHA-256 bcd04309f60283a8df3bd84c144cbac970e9e035a3a6b46f86426147c1195267, has the yes of the reader (Site__Agent__Maestro 3a6e26a). Its two GitHub links open for a stranger: a page reader without an account opened both on 31 December 2026, as cl-2.rm.conductor tells, and I opened the one to the plan too.

The first README stays byte for byte as it was. No condition asks for a change in it. It links to version 10, "as it stood on 31 December 2026"; what is newer stands here.

## 10. Every condition, whose it is, and where it is met
"In the plan" means that the rule is written, and not that it is done.

| Whose | Condition | Where | State |
|---|---|---|---|
| Account C, security: V1 | The licence names the one use of the access. No environment print, no trace, no unfiltered `sgit vault info`. Each use written down | part 1; role.md | In the plan. The licence is open. What sgit prints goes nowhere, where V1 allowed a file that is deleted at once |
| V2 | One spare, sealed, and opened as a try before the first run. The sealed file names fingerprint and vault id, never the key | part 4 | In the plan |
| V3 | The old vault is marked as superseded in the index. A leak is an incident with its time | parts 3 and 5 | In the plan |
| V4 | Two hands before each push: security reads every file at the exact hash, and a recorded scan | part 2; role.md, the gate | In the plan. For the seven runs the yes of cl-1.security.semgrep and the recorded scan are enough, says the reader, where that yes stands at the same hash. It checks that at hand-in, with the pictures. The index and runs.json are not written yet |
| V5 | One failure stops the group. I correct nothing. The rule that failed is written down, never the words | part 2; role.md | In the plan, and tried in part 7 |
| V6 | The first push is a README only, read by security first | part 1 | The reader has said yes to it. The push is not made |
| V7 | Until Dinis says otherwise in my session, I ask for each group | part 8; role.md | In the plan |
| Account C, ABP: RV1 | The one use, its bounds and its record stand in role.md and setup.json | role.md; setup.json | Met at 677a2f1, says cl-3.abp. It stands for the files at 3d4e7de too (f95bbc3) |
| RV2 | role.md says that the history stays, and has the gate before each push | role.md | Met at 677a2f1, says cl-3.abp |
| Account C, security, for the move: RB1 | The licence names the one use and how the access reaches the server. This one vault only, to make it and to push to it. One program uses the access, and it and the changed command are read at their hash before they run. Pushes only after the gate and within Dinis's yes. Each use recorded, and looked for after each push. Any other use is an incident | part 1; role.md | In the plan. Both programs are read, with a yes by hash (a4bf462). The licence is open |
| RB2 | The holder is in the licence. The active key, checked right before sealing. Sealed and shown to open before the first run. Sealed again when b.maestro moves | part 4 | In the plan. The licence is open |
| RB3 | The security reader for new bytes is in the licence, and says yes to the hash of the README | parts 2 and 9 | cl-3.security-accountant is the reader, with its limits, and its yes stands. The licence is open |
| RB3, its limits | A second security agent for runs, and another agent that checks the gate | part 2; [gate-check.md](gate-check.md) | In the plan. The check is open |
| RB4 | Both GitHub links of the README open for a stranger, or a new README, hash and yes | part 9 | Done |
| cl-2.accountant: C2 | setup.json: a use of a paid or metered service, the access included, is a paid run or is named in the licence | setup.json, budget | Done |
| C3 | Tokens and US dollars of the first push in now.md | now.md | At the first push |
| C4 | Who pays, the limits, the sizes, a cap for one run | part 9 | Done. Who holds the bill is not known, and is asked |
| C5 | Whether a schedule wakes me | part 9; setup.json; role.md | Done: none does |
| cl-2.jml: J1 | The holder shows it with a test text, never with the real spare | part 4 | In the plan |
| J2 | The hand-over of the holder. A leak of its key counts as a leak of the vault's key | parts 4 and 5 | In the plan. The licence has to allow the one use |
| J3 | My own hand-over | part 4 | In the plan |
| J4 | The bounds of the access: a promise and not a control, one program, a reading at its hash, a look after each push, what a yes covers | parts 1 and 5 | In the plan. The program is read, with a yes by hash (a4bf462) |
| J5 | I alone write | role.md | In my role. For the licence of cl-2.rm.evidence, through cl-2.rm.conductor |
| J6 | The sentence beside the key that only reads | part 6 | In the plan |

The numbers J1 to J6 are mine. The conditions of cl-2.jml reached me by message; it has confirmed them as they stand here, on 31 December 2026, with no further condition, as cl-2.rm.conductor tells. The others were read at source: V1 to V7 and RV1, RV2 in Site__Agent__Maestro 4596fc37 (written for cl-1.rm.vault), RB1 to RB4 in 50803ec, the last look with the limits of the reader in 3a6e26a, the pass of cl-3.abp in 9df57c6, C2 to C5 in Site__Agent__Accountant f8bd551.
