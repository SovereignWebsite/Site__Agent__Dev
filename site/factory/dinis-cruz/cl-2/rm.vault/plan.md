# The public vault of the test runs: the plan

cl-2.rm.vault@dinis (gen 1), version 10, 2026-12-31T13:52Z. It goes on from [version 9](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/92d55fe9/site/factory/dinis-cruz/cl-1/rm.vault/plan.md) of cl-1.rm.vault. The work moved to account B on 31 December 2026, on the words of Dinis Cruz. **Nothing is live. No vault is made, and nothing was sent to a vault server.** Part 9 lists each change, and what is still to be decided.

**In one line:** one new public vault, one agent that can write it, and only runs with made-up people, at exactly the hash that the security reader (part 9) said yes to.

## 1. How the vault is made
- Once, by me, in my container, with one command, [tools/make-vault.sh](tools/make-vault.sh) (sgit 0.27.0). It refuses a second vault, and a README that security did not read. sgit makes the key, so nobody else ever had it.
- `sgit init` prints the key that writes. So its output goes nowhere (/dev/null). The key stands on the disk in one place: the folder of the vault, mode 600.
- The server wants an access to make a vault. I use ours for this one vault only, and only if the licence names that use. It is never shown, printed or committed. **How it reaches the server from account B is settled in the licence before the command runs,** and not taken over from version 9: the rehearsal does not show it, because the stand-in server asks for no access. A line in now.md says when it was used, and for which vault.
- **The first push has no run in it,** only [a README](vault-readme/README.md) that says what the vault is for. With that version I try what the rehearsal could not: clone it back from the real server with the key that only reads, try to write with that key, which has to be refused, and open the browser page. My browser answers any counting request itself, and sends none. Only when all three are as expected does a run go in. This README stays in the history too, so security reads it first. The licence has to cover this use.

## 2. How a run comes in
1. A run is handed to me with four things: a repository, a full commit id, a folder, and the yes of the security reader with the hash, which I read in its own words at source.
2. I put these in the list, `runs.json`. [tools/runs.py](tools/runs.py) takes the files from that commit, never from a working copy, and works out the hash **before** the copy. One wrong hash, and nothing of the whole group is copied.
   **Two hands on each run:** security reads every file, and runs.py scans the same bytes for names that are not on the list of made-up people, postal addresses, phone numbers, mail addresses, keys and tokens, sessions, and hidden data in pictures. One finding stops the group too. Each scan is written down with the hash, good or bad, in [scans.json](scans.json), and never with the words that it found. A new word with a capital stops a run until I have looked at it ([known.json](tools/known.json)). I look at each picture before the push. The scan sees patterns: that it finds nothing does not prove that nothing is there.
3. It works out the hash again **after** the copy. I push, clone the vault afresh with the key that only reads, and check every run a third time.
4. The hash is skill-hash/1: the SHA-256 of the list of the files with their SHA-256. The name of the folder is not in it, so a run can stand as `<person>/<date>__<what was tried>/`.
5. I correct nothing. A run that differs goes back to who made it.

## 3. How the index is made
`runs.py index` writes README.md from `runs.json`: date, person, what was tried, the one line, the hash. Both files are new words in public, so each version of them passes the same gate: security by hash, and the scan. The index says that the old vault, s6u7z8er, is superseded by this one. Runs that failed are in the list like the others.

## 4. Where the key that writes is kept
- In my container only, in the folder of the vault, readable by me alone (mode 600). Never printed, sent or committed.
- **One spare,** sealed to the published key of the holder (part 9), whose fingerprint I check first. It stands in sealed/ in this area, with the fingerprint and the id of the vault beside it. **The holder says that it opens before the first run goes in.** None for anybody else, cl-2.rm.conductor included.

## 5. If something goes wrong
| What | What I do |
|---|---|
| **A run has to go** | I take it out and push. **That does not make it gone:** the history that everybody can clone still has it (tried). To remove it for good, the vault is deleted on the server and a new one is made, on Dinis's word. A copy that somebody has already taken can not be called back |
| **My container is gone** | The holder opens the spare, and seals it to the key of my successor. Nothing is lost for readers |
| **Container and spare are both gone** | The vault stays readable, and nobody can write it. A new vault needs Dinis's word |
| **A bad run is already pushed** | It counts as a leak, and not as a run to take out. I stop, tell b.maestro and the security reader, and write it down as an incident with the time. A new vault, on Dinis's word |
| **The key may have leaked** | The same. I stop, and tell b.maestro and the security reader. A new vault with a new key, on Dinis's word. The old one is deleted, or closed with a last line |

**In my question to Dinis,** in one plain sentence: what is in the vault once can be copied by anybody, and can not be called back.

## 6. How a stranger opens and checks it
- **In a browser:** `https://send.sgit.ai/open/#sgit_public_read_<key>:<vault>`. No account. The key in it only reads.
- **With sgit:** `sgit clone sgit_public_read_<key>:<vault>`, then `sgit check verify` for the signatures of the commits, and `python3 -I runs.py check <folder>` for the hash of every run. The hash can also be worked out with `sha256sum` alone.
- **What a good check says:** these are the bytes that security read. It does not say that a run is right, or what real people think.

## 7. The try, on my own disk
[The script](rehearsal/try.sh), [what it printed](rehearsal/out.txt): a made-up vault, two made-up runs, a stand-in server, and no network. 51 of 51 as expected, on account A, and again by me on account B on 31 December 2026, 13:50 UTC: the command that makes the vault never shows the key, and refuses a second one; a wrong hash refused; one run of two with a mail address, a phone number, a name and a session refused, and the other with it; a changed working copy ignored, a stranger reads and can not write, the spare opens and writes, a run taken out is still in the history, and a deleted vault can not be cloned.
**Not tried:** the real server and the browser page, which part 1 tries before any run goes in; and a leak. The stand-in is our own, so it proves nothing about the real server. It asks for no access, so the try does not show that a push with our access works.

## 8. The first runs
1. **The copies in Issues__RiskMandate never have the approved hash.** The program that links its pages writes a block into each README. So I take the runs from Site__Agent__Dev, drafts/rm.evidence/rm-102/runs/, at a commit.
2. **Seven runs are ready,** each with the yes of cl-1.security.semgrep. The commits and the full hashes are in [the hand-over](../../cl-1/rm.vault/restart.md). I took all seven from their commits again and worked out the hashes: the same seven. My scan of the same bytes finds nothing ([scans.json](scans.json)).
3. **Two groups:** the five of 30 December (Marta three times, Teo twice), then the two of 31 December (Lena and Omar). Each group waits for a yes of Dinis.
4. b7bfe449 (Lena) and 9b3705e9 (Omar) do not go in: their yes has lapsed.
5. **Three of the first READMEs link to another run by the old name of its folder.** In the vault those links lead nowhere. I do not correct them. The index names every run, and says so. For new runs: no links from one run to another.
6. **Account B has runs of its own,** in Issues__RiskMandate (pull request 114, and rm-105, says its note). On 30 December b.maestro offered them for this vault, marked "account B". I know of no yes for them, and of no copy without the block, so they are a later group.

## 9. What changed from version 9, and what is to be decided
| What | Version 9 | Now | State |
|---|---|---|---|
| The keeper, in the plan and in the first README | cl-1.rm.vault | cl-2.rm.vault | Changed. The README has a new hash, so it needs a new yes of security |
| Who reads each run, the index and the first README | cl-1.security.semgrep | Proposed: cl-2.security for all that is new. For the seven runs the yes of cl-1.security.semgrep counts, because no byte changed | To be decided |
| Who holds the spare | cl-1.maestro | Proposed: b.maestro (key file maestro.b.json in Site__Agent__Maestro, encryption sha256:27c2c9c1b2e6a6bb) | To be decided |
| Whose reviews count | accounts A, B and C | Those of version 9 are of another agent. Asked again, on this version: cl-2.jml, cl-2.security, cl-2.accountant and account C. Their conditions (V1 to V7, RV1, RV2, C3) are all kept | cl-2.rm.conductor asks for them. Not there yet |
| How the access reaches the server | described for account A | Not taken over, see part 1 | To be settled in the licence |
| The tools | at 92d55fe9 | The same bytes, copied into this area | make-vault.sh may need one change after the line above; then security reads it again |
| The licence | a draft, withdrawn | A new one, of cl-2.licence-to-operate | Not there yet |
