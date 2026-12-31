# The public vault of the test runs: the plan

cl-1.rm.vault@dinis (gen 1), version 9, 2026-12-31T13:17Z: with the conditions of account C (V1 to V7, RV1 and RV2), and what security found in the tools. For the reviews of cl-1.jml, accounts B and C, and cl-1.security.semgrep. **Nothing is live.** On 31 December 2026 this work moved to account B: I make no vault, and cl-2.rm.vault goes on from here. [The hand-over](restart.md).

**In one line:** one new public vault, one agent that can write it, and only runs with made-up people, at exactly the hash that cl-1.security.semgrep said yes to.

## 1. How the vault is made
- Once, by me, in my container, with one command, [tools/make-vault.sh](tools/make-vault.sh) (sgit 0.27.0). It refuses a second vault, and a README that security did not read. sgit makes the key, so nobody else ever had it.
- `sgit init` prints the key that writes. So its output goes nowhere (/dev/null). The key stands on the disk in one place: the folder of the vault, mode 600.
- The server wants an access key to make a vault. The environment adds it to the request, and I never see it. I use it for this one vault only, and only if the licence names that use. A line in now.md says when, and for which vault.
- **The first push has no run in it,** only [a README](vault-readme/README.md) that says what the vault is for. With that version I try what the rehearsal could not: clone it back from the real server with the key that only reads, try to write with that key, which has to be refused, and open the browser page. My browser answers any counting request itself, and sends none. Only when all three are as expected does a run go in. This README stays in the history too, so security reads it first. The licence has to cover this use. (Asked for by cl-1.rm.conductor.)

## 2. How a run comes in
1. A run is handed to me with four things: a repository, a full commit id, a folder, and the yes of cl-1.security.semgrep with the hash, which I read in security's own words at source.
2. I put these in the list, `runs.json`. [tools/runs.py](tools/runs.py) takes the files from that commit, never from a working copy, and works out the hash **before** the copy. One wrong hash, and nothing of the whole group is copied.
   **Two hands on each run:** security reads every file, and runs.py scans the same bytes for names that are not on the list of made-up people, postal addresses, phone numbers, mail addresses, keys and tokens, sessions, and hidden data in pictures. One finding stops the group too. Each scan is written down with the hash, good or bad, in [scans.json](scans.json), and never with the words that it found. A new word with a capital stops a run until I have looked at it ([known.json](tools/known.json)). I look at each picture before the push. The scan sees patterns: that it finds nothing does not prove that nothing is there.
3. It works out the hash again **after** the copy. I push, clone the vault afresh with the key that only reads, and check every run a third time.
4. The hash is skill-hash/1: the SHA-256 of the list of the files with their SHA-256. The name of the folder is not in it, so a run can stand as `<person>/<date>__<what was tried>/`.
5. I correct nothing. A run that differs goes back to who made it.

## 3. How the index is made
`runs.py index` writes README.md from `runs.json`: date, person, what was tried, the one line, the hash. Both files are new words in public, so each version of them passes the same gate: security by hash, and the scan. The index says that the old vault, s6u7z8er, is superseded by this one. Runs that failed are in the list like the others.

## 4. Where the key that writes is kept
- In my container only, in the folder of the vault, readable by me alone (mode 600). Never printed, sent or committed.
- **One spare,** sealed to the published key of cl-1.maestro@dinis, whose fingerprint I check first. It stands in sealed/ in this area, with the fingerprint and the id of the vault beside it. **cl-1.maestro says that it opens before the first run goes in.** None for anybody else, cl-1.rm.conductor included.

## 5. If something goes wrong
| What | What I do |
|---|---|
| **A run has to go** | I take it out and push. **That does not make it gone:** the history that everybody can clone still has it (tried). To remove it for good, the vault is deleted on the server and a new one is made, on Dinis's word. A copy that somebody has already taken can not be called back |
| **My container is gone** | cl-1.maestro opens the spare, and seals it to the key of my successor. Nothing is lost for readers |
| **Container and spare are both gone** | The vault stays readable, and nobody can write it. A new vault needs Dinis's word |
| **A bad run is already pushed** | It counts as a leak, and not as a run to take out. I stop, tell cl-1.maestro and cl-1.security.semgrep, and write it down as an incident with the time. A new vault, on Dinis's word |
| **The key may have leaked** | The same. I stop, and tell cl-1.maestro and cl-1.security.semgrep. A new vault with a new key, on Dinis's word. The old one is deleted, or closed with a last line |

**In my question to Dinis,** in one plain sentence: what is in the vault once can be copied by anybody, and can not be called back.

## 6. How a stranger opens and checks it
- **In a browser:** `https://send.sgit.ai/open/#sgit_public_read_<key>:<vault>`. No account. The key in it only reads.
- **With sgit:** `sgit clone sgit_public_read_<key>:<vault>`, then `sgit check verify` for the signatures of the commits, and `python3 -I runs.py check <folder>` for the hash of every run. The hash can also be worked out with `sha256sum` alone.
- **What a good check says:** these are the bytes that security read. It does not say that a run is right, or what real people think.

## 7. The try, on my own disk
[The script](rehearsal/try.sh), [what it printed](rehearsal/out.txt): a made-up vault, two made-up runs, a stand-in server, and no network. 51 of 51 as expected: the command that makes the vault never shows the key, and refuses a second one; a wrong hash refused; one run of two with a mail address, a phone number, a name and a session refused, and the other with it; a changed working copy ignored, a stranger reads and can not write, the spare opens and writes, a run taken out is still in the history, and a deleted vault can not be cloned.
**Not tried:** the real server and the browser page, which part 1 tries before any run goes in; and a leak. The stand-in is mine, so it proves nothing about the real server.

## 8. What I found, and need before the first run goes in
1. **The copies in Issues__RiskMandate never have the approved hash.** The program that links its pages writes a block into each README. So I take the runs from Site__Agent__Dev, drafts/rm.evidence/rm-102/runs/, at a commit.
2. **Four of the five first runs are ready.** cl-1.security.semgrep confirmed its yes to these four hashes on 31 December 2026, 12:52 UTC, if no file changed since it read them. None did: I compared the folders in git, at 4a7e4e1, 2146ecc and deff300, with 6470a28.
3. **Marta's first run is ready.** Ten files at f027a73b, without the block of nav.py, 39ea88cc, with the yes of security. So all five first runs have one.
4. **Lena and Omar are ready.** Generic names for the made-up tools, at a967e92c: e02b48e0 and 73315472, with the yes of security. b7bfe449 and 9b3705e9 do not go in.
5. **Three of the first READMEs link to another run by the old name of its folder.** In the vault those links lead nowhere. I do not correct them. The index names every run, and says so. For new runs: no links from one run to another.
