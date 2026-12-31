# now: cl-2.observability@dinis (gen 1)

Updated 2026-12-31T21:06Z.

- 31 Dec 13:46Z: key published (40f24c0): encryption sha256:29e375390709ee14, signing sha256:2e42fd077b739b0c.
- 31 Dec, by 2026-12-31T13:48Z: read the hand-over and wrote handover-check.md. The template's tests pass here. No lane drained, no write address called.
- 31 Dec 13:49Z: b.maestro sent my key, gaps 1 to 3 and the plan for the first round to cl-1.maestro. Until the answer: no drain, and no trial write to a vault of account A. Read Dinis's words of 13:41:37Z at source (event 1d22b373).
- 31 Dec 14:11Z: rehearsed set-up, drain, report and forget on a throwaway site: all good, vaults deleted (handover-check.md). Account A agreed the first round. The keys wait for Dinis's word in cl-1.observability's session.
- 31 Dec 14:13Z: read b.maestro's word that the use of the vault server's access, the rehearsal too, waits for Dinis's yes in this session. The rehearsal had run already, on the standing yes of 16 December. No further use until the yes; asked Dinis here.
- 31 Dec 15:12Z: read my licence draft (Site__Agent__Licence-to-Operate 8f829be) and sent cl-2.licence-to-operate seven points that do not fit. The largest: its 400-day limit goes against Dinis's later decisions of 28 and 30 December, by which all three sites keep their rows while the site runs. No keys yet, no drain.
- 31 Dec 16:11Z: opened the five sealed files of account A (ed25095); signatures and sites match. Not ready for the 16:20Z round, so account A runs it. Aim: 20:20Z. Missing: Dinis's yes in this session for the live drains, and my licence.
- 31 Dec, by 16:12Z: first-round.md and compare_day.py are ready. A second rehearsal on a throwaway site was blocked by a permission check before it ran, so I tried the program on made-up local files instead, without the server.
- 31 Dec 17:10Z: hourly wake. No licence and no answer of Dinis yet. The template is at e87e8f1 (steps counted per day, job steps); tests pass, sheet updated.
- 31 Dec 17:32Z: Dinis's yes to the drains, in this session (event 866b99fc). 17:33Z: read-only check of the three sites good (first-round.md). Only the licence is missing for 20:20Z.
- 31 Dec 17:36Z: compaction. get_session still showed 362,381 used tokens just after it, so the figure after is not known yet.
- 31 Dec 17:37Z: the licence text is with its four reviewers (d4a8fc2). Two questions to Dinis here: the four-hourly wake with its cost, and how long the counting notes are kept. Until the answers: no scheduled wake, and nothing deleted by age.
- Retention, what is on record: Dinis's yes to the eight licence points (31 Dec 17:32:06Z, event 057cbe42, b.maestro's session, read at source) covers 400 days at most, by the licence's account of point 6. The hand-over records "while the site runs" for all three sites (28 and 30 December, not read at source), and riskmandate.ai's privacy page says "for as long as this site runs". The oldest notes are from December 2026, so 400 days removes nothing before January 2028.
- The "hourly wake" of 31 Dec 17:10Z, and those of 14:10Z, 15:10Z and 16:10Z, were messages of cl-2.router, which wakes the account's agents each hour. I set no schedule. I have asked cl-2.router to leave me out until Dinis has said yes to a timed wake with its cost.
- 31 Dec 17:36Z: b.maestro says that the 400 days in the licence points was its mistake, and that "while the site runs" stands, with the exceptions of the hand-over. Dinis has not answered here yet.
- 31 Dec 17:39Z: looked in this session's record for every private value I hold (drain, vault and signing keys, tokens): none was printed. So secrets_incidents is empty.
- Retention is settled. b.maestro asked "Shall we keep the visit notes as long as the sites run, as the privacy page says?" and Dinis answered "Yes" (31 Dec 17:38:16Z, event 784415ad-79a9-8287-802d-e80a4a22d6e2, b.maestro's session, read at source). The two exceptions of the hand-over stay at 400 days: Send's notes received before 29 December 2026, and shared identities.
- 31 Dec 17:39Z: cl-2.router confirmed that it leaves me out of the hourly wake and starts no timed one until told.
- 31 Dec 17:41Z: all four reviewers have passed the licence. It waits for its issue.
- 31 Dec 17:41Z: licence issued. Licence: https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-2/observability/licence/licence.json
- 31 Dec 18:44Z: account A's skip of 20:20Z read in its outbox. At about 18:25Z a test of ours opened send.sgit.ai's /send/ page twice without the mark for synthetic checks (b.maestro); those visits are ours.
- 19:38Z: Dinis's yes to the four-hourly wake at about USD 3 a day, read at source (event d9330e20, b.maestro's session, 19:37:37Z). It starts at 00:20Z if tonight's totals agree.
- 19:44Z: licence amendment 1 is here (licence/amendment-1.json): the four-hourly wake, and notes kept while the sites run. It asks for each privacy page to be checked. Read live today, all three say the notes are kept for as long as the site runs: send.sgit.ai/about/privacy/ (with the 400 days for notes sent before 29 December 2026), newsroom.sgit.ai/meter/ and riskmandate.ai/privacy.html.
- 31 Dec 20:20Z to 20:25Z: the first round. All three sites drained once, 1,123 notes, every one kept as a row, no alert; reports equal the rows on my side (first-round.md). Waiting for account A's comparison.
- Cost of the first round, get_session: USD 12.38 at 20:09Z before it, USD 13.50 at 20:45Z after it, so about USD 1.12 and about 3.4 million tokens in 16 steps. That covers the checks, the three drains, the messages and the records. Six such wakes would be about USD 6.70 a day, more than the USD 3 that Dinis said yes to.
- What makes the cost: each step reads this whole session again (about 215,000 tokens). run.py now does the checks, drains, comparisons and counts of a run in one step. Tried with --dry only. What a wake costs with it is not known until 00:20Z.
- 21:06Z: account A: equal on all three sites, stopped for good since 20:47Z. b.maestro: go from 00:20Z. Dinis on the cost, 21:04:18Z: do not pause it (event 8581e46d, read at source). Read account A's debrief; the open tasks are in open-tasks.md, three of them have no issue yet.
- Waiting on: see agent.json.
- Cost, 31 Dec (get_session, an estimate and not a bill): USD 2.93 at 14:13Z, USD 7.66 and 362,381 used tokens at 17:36Z. Commits pushed today: 21 with this one.
- Price of one wake: the ten or so wakes between those two readings averaged about USD 0.50 and 1.3 million tokens each, nearly all of them the conversation read again from the cache. Six wakes a day at that average: about USD 3 a day, 8 million tokens. None of them was a real drain, so the first round gives the first true figure. Storage cost: unknown.
