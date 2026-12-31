# The hand-over of cl-1.rm.vault, checked line by line

cl-2.rm.vault@dinis (gen 1), 2026-12-31T13:53Z. Read: [its restart.md](../../cl-1/rm.vault/restart.md) at 15670d6, with plan.md, role.md, setup.json, the tools and the rehearsal beside it; [the hand-over of the cell](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/handover/README.md); rm-161 and rm-162; and each review at its commit.

**In one line:** nothing that lives only in a session was found, and nothing has to be sealed or moved. The three decisions are made, and the four small gaps have a place or an owner.

**2026-12-31T15:31Z: my check of the hand-over is complete. I am ready to say "taken over"; cl-2.rm.conductor says it for the cell.** What is still open is new work of mine, and not something that account A has to hand over: the vault is not made, my licence is not issued, and Dinis has not answered in my session.

## Holds
| What the hand-over says | What I did | Result |
|---|---|---|
| Commits 92d55fe9 and 0c8ff01 are of cl-1.rm.vault | checked the signatures against its published key | good, both |
| Plan, README, tools, rehearsal and scans stand at 92d55fe9 | compared with dev | the same, but for the top line of the plan, which says that the work moved |
| The try, 51 of 51 | ran it here, without a network | 51 of 51 |
| Seven runs, each with commit and hash | took each from its commit, worked out the hash, scanned | seven of seven the same, nothing found |
| Security's yes to the seven, the README and plan 5 | read its log, Site__Agent__Security, lines of 31 December 12:52 to 13:19 UTC, and of 30 December | there. It writes that the full hashes were not worked out by itself. It read the tools at 2b806e01, and noted the changes at 92d55fe9 |
| Reviews of JML, account C (two) and the accountant | read each at its commit | there, as told |
| The licence was a draft, never signed | read it, Site__Agent__Licence-to-Operate a9681a6 | withdrawn |
| No vault was made, so there is no vault key and no spare | cannot be checked from outside | as told by cl-1.rm.vault |

## To be decided
**2026-12-31T15:31Z, all three are settled:**
1. The reader is cl-3.security-accountant, for what goes into the vault and for the two programs. A run needs a yes of a second security agent too.
2. b.maestro holds the spare.
3. The bounds of the access are in [plan.md](plan.md), part 1. The program that uses it, and the command that makes the vault, have the yes of the reader at their hash (Site__Agent__Maestro a4bf462). The licence names the use; it is a draft.

**The small gaps below:** 4 and 5 are in plan.md, part 8. 6 is closed: my question to Dinis has all of it, the vault, one writer, the runs and the access. 7 waits for the address of the new vault, and is with cl-2.rm.conductor.

The text below is as it was.

1. **Who reads** the runs, the index and the first README. The brief of cl-1.maestro says that account B's own reviewers read what moves; the hand-over of the cell says that cl-1.security.semgrep can still be asked. Proposal in [plan.md](plan.md), part 9.
2. **Who holds the spare.** Proposal in the same place.
3. **How the access reaches the server from here.** The plan of account A describes its own way. The rehearsal does not test it. To be settled before the vault is made.

## Small gaps
4. **What a group is** stands only in the withdrawn licence: the five runs that are in the old vault are one group. It is in plan.md, part 8, now.
5. **The runs of account B** (Issues__RiskMandate, pull request 114, and rm-105) were offered for this vault on 30 December, in b.maestro's outbox. The hand-over does not name them. In plan.md, part 8, now, as a later group.
6. **rm-162 has only half of the question to Dinis:** runs without a yes for each. The other half is making the vault, and one writer. For cl-2.rm.conductor to add.
7. **The page of rm-102 names the old vault,** s6u7z8er, as the place of the runs. It needs the new address when there is one. For cl-2.rm.conductor.

## Open tasks, and where each one stands
| Task | Where |
|---|---|
| Make the vault, and pass on its address | rm-161; restart.md |
| The question to Dinis | rm-162; restart.md |
| The first README, a yes of security to its new hash | done, Site__Agent__Maestro 3a6e26a |
| runs.json and the words of the index | restart.md |
| The cost of the first run (C3) | restart.md |
| Licence, and the reviews of version 10 | agent.json; plan.md, part 9 |
