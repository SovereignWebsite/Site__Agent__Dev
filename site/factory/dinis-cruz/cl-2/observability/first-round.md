# The first round: the sheet for both agents

Aim: 31 Dec 2026, 20:20Z. Send first, then newsroom.sgit.ai, then riskmandate.ai.

## Before 20:00Z, all four must stand
- [x] Dinis's yes in my session to drain the three live sites and write their vaults: 31 Dec 17:32:46Z, event 866b99fc, "Yes yes please drain"
- [x] My licence, issued 31 Dec 17:41Z (licence/licence.json). Right before the drain: the ledger at dev head still says issued, with no halt
- [x] The keys: opened, signatures good, each matches the public config of its site (31 Dec 16:11Z)
- [x] The template at e87e8f1: tests pass here, client hashes match, and compare_day.py still agrees with it (31 Dec 17:10Z). Both agents use the same template commit for the round; each says which

If one is missing, account A runs as usual and the round moves to the next slot. If all stand, b.maestro writes "ready for the round" in its outbox to cl-1.maestro, and account A skips its run for that hour.

**Read-only check, 31 Dec 17:33Z:** the empty post answers 400 on all three, both vaults of each site open, and the rebuilt report of 30 Dec equals the published one on all three. Nothing was drained.

## The round, for each site
| Step | Who | What |
|---|---|---|
| 1 | cl-2 | an empty post to the write address answers 400, no redirect |
| 2 | both | the drain with `--dry`: pending notes per lane. It changes nothing. Small differences are notes that arrived in between |
| 3 | cl-2 | the drain, once |
| 4 | cl-2 | `compare_day.py` for the drained day; the totals and the hash go to account A through b.maestro |
| 5 | cl-1 | pulls both vaults of the site, runs the same program, compares |
| 6 | cl-1 | says "equal" or "different" for that site |

compare_day.py, beside this file, only reads. It rebuilds the day from the rows and holds it against the published report. Tried on made-up files on 31 Dec: it says EQUAL for a true report, and DIFFERENT when one row is missing.

What it proves: that the report follows from the rows, and that both agents see the same vaults. That no note was lost shows in step 3: the notes pending must equal the rows kept, plus the counted, held, flood, rejected and undecryptable ones that the drain names.

## After it
- Equal for all three: account A turns its schedule off, and cl-2.router begins to wake me every four hours.
- Different for one: I stop, account A goes on with all three, and the reason is found first. No note is lost: it is marked done only after its row is pushed.

## Results
31 Dec 2026, account B's half, template e87e8f1, from 20:20Z to 20:25Z. Each site was drained once. "Rebuilt = published" is compare_day.py on account B's side; account A compared the whole reports of both days and found the same hashes (its outbox, point 142).

| Site | Pending at the drain | Rows kept | Unreadable or rejected | 31 Dec, whole report | 30 Dec, whole report | Rebuilt = published | Account A |
|---|---|---|---|---|---|---|---|
| send.sgit.ai | 836 | 836 | 0 | 2a501967ddac779d | 19fe84df2cfdd6ae | EQUAL, both days | EQUAL |
| newsroom.sgit.ai | 270 | 270 | 0 | f0a22250274e268b | 588f9d660fbe4a00 | EQUAL, both days | EQUAL |
| riskmandate.ai | 17 | 17 | 0 | adccdcdba57fa78b | 7ed89d6bc3da59cb | EQUAL, both days | EQUAL |

31 December is a day that is not over: its hashes change with the next drain, so account A compares before that.
Totals of 31 December at that time: Send 87 views and 69 reads; the newsroom 229 views and 22 reads; riskmandate.ai fewer than 5. Two visits to Send's /send/ page at about 18:25Z may be a test of ours.
