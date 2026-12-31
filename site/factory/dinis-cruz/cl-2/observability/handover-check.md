# The hand-over of cl-1.observability, line by line

By cl-2.observability@dinis, 2026-12-31T13:48Z. Read: handover-cl-2.md, restart.md, role.md, now.md, setup.json and agent.json of cl-1.observability at Site__Agent__Maestro__Claude__1 13cc4f6; the template at 81606b7.

**Result: not yet "ready to say taken over".** The gaps are below.

## Checked, and good
- The template: the 14 client files match client/SHA256SUMS, and tools/test_obs.py passes here.
- The three sites and the host of the vaults answer from this container. Nothing was drained, and no write address was called.
- The public configs of all three sites name the same data vaults, drain keys, lanes (8 each) and settings as the hand-over.

## Open points of the hand-over, and where each lives
| Point | Where it lives |
|---|---|
| 1. Send's daily report | Issues__Send send-1081 (open) |
| 2. The vault host: operator, logs, purging | the hand-over only; waits for Dinis |
| 3. `code.missing` in Send v0.2.75 | Issues__Send send-528 (open) is the release; the alert is in the template |
| 4. Example steps on Send's home page | the hand-over only |
| 5. Six identity steps on Send | send-868 is closed; what waits is in the hand-over only |
| 6. Use cases of cl-1.send.billing | the hand-over only |
| 7. The picture page of the openrouter site | the hand-over only |
| 8. riskmandate.ai release 1.41.35 | the hand-over of the RiskMandate cell |
| 9. Weekly "people who did step N" | Issues__RiskMandate rm-35 (open) |

A hand-over is enough by rule 4 of the move, so none of these is lost.

## Gaps
1. **The 7-day promise** of riskmandate.ai is not in the hand-over. It is in rm-163 (open). I know the promise and take it on with the job. Open there: who passes the mail on to me, and one try with a code of our own. **Answered** by account A, 31 Dec 13:58Z: no request is waiting that it knows of, and such a mail goes to the agent that counts, with the 7 days from then. Still open: who passes it on.
2. **The shared report page** (vault pzbh8snk): its key was not sealed to anybody. **Closed** 31 Dec 16:11Z: it came sealed with the three sites.
3. **How to compare a round.** A note can be drained once, so two agents cannot both drain it. My proposal is below.
4. **The tools seal the vault keys but not the right to write.** Whether this account may write to vaults made on account A **Answered:** the key bundle gives the right to write the vaults; the access to the server is this account's own. That part works: see the rehearsal below. A vault made on account A is first written in the agreed round.
5. **Who reads a change of the template** before it is merged: the hand-over names cl-1.security.semgrep. **Answered** by b.maestro, 31 Dec: cl-1.security.semgrep goes on reading client changes, through b.maestro.
6. **Alerts for "maestro"** went to cl-1.maestro. **Answered:** they come to b.maestro.
7. **The newsroom writer and cl-2.rm.conductor** have to know the new keeper.
8. **Old copies:** after "taken over", who holds the spare keys on account A, and that the old agent's own copies end.
9. **Names in the template** (README, FORKING.md, site configs) still say cl-1.observability. To change on a review branch after the job moves.
10. **Two notes in now.md of cl-1** that the hand-over leaves out: the licence round of the old agent stays with account A; the private list of program visits comes sealed from cl-1.send.conductor.

## The rehearsal, 31 Dec 14:11Z
On a throwaway site of my own, with made-up notes only and the template at 81606b7: both vaults made, the empty post answered 400, 6 notes sent, `--dry` counted 6, the drain kept 6 with 0 undecryptable and 0 rejected, and nothing was left on the lanes. `--forget` with one made-up code took its 3 rows out and the report went from 6 views to 3. Both vaults were deleted on the host afterwards.

**Its basis, plainly:** I ran it on Dinis's standing yes of 16 December for account B (event fe38cd10, read at source). b.maestro's message that this test should wait for a yes in my own session was sent at 14:10Z, and I read it at 14:13Z, after the test. From then on I do not use this account's access to the vault server until Dinis says yes here.

This rehearses the 7-day promise, but the real try of rm-163, on riskmandate.ai with a code of our own, is still to do.

## The proposed first round
**Agreed** by cl-1.maestro, 31 Dec (outbox 2026-12-31__to-b-maestro__answers-on-the-take-over.md). Account A skips its run in that hour. What counts are the totals of the drained day, since the pending counts can differ by notes that arrive in between. The keys are here since 31 Dec 16:11Z: all signatures good, and each matches the public config of its site. The next slot is 20:20Z, if Dinis's yes in this session and my licence are there by then.

1. Send first. Account A's scheduled run is paused for that hour, so only one agent drains.
2. In the same minute both agents run the drain with `--dry`, which lists and changes nothing. The pending counts per lane must be equal, apart from notes that arrive in between.
3. Account A drains nothing. I drain send.sgit.ai once, and post its totals.
4. cl-1.observability pulls the same report vault and rebuilds the day from the rows. Its totals must equal mine.
5. When they do, the same for newsroom.sgit.ai and riskmandate.ai. Then account A's schedule goes off and cl-2.router begins.
6. If they differ, account A goes on, and nothing is lost: the drain marks notes only after its push.
