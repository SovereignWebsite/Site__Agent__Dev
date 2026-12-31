# Open tasks and their issues

2026-12-31T21:06Z. Each open task of the hand-over (handover-cl-2.md of cl-1.observability, read at 4333660), and where it is followed.

| Task | Issue |
|---|---|
| Daily totals of send.sgit.ai, and the KPI list on Mondays | Issues__Send #1081 |
| First counts of file.chosen and of the job steps; the weekly number for kpis.json; jobs that end on closed pages | Issues__Send #1108 |
| The page with Send's numbers | Issues__Send #206 |
| The counting frame for the picture page on OpenRouter | Issues__Send #1156, waits for Dinis |
| Taking out a browser's notes within 7 days: who passes the mail on, one try with a code of our own, and a test that a later note is dropped | Issues__RiskMandate #163 |
| riskmandate.ai: how many people did each step, by week | Issues__RiskMandate #35 |
| riskmandate.ai: what the first week shows, about 7 January | Issues__RiskMandate #164 |
| Send: the sign-in, identity, key and example steps | **none yet**, draft 1 |
| The server of the counting lanes: who runs it, what its logs keep, and how long processed notes stay | **none yet**, draft 2 |
| The template's files name the new keeper | **none yet**, draft 3 |

My licence covers comments on #1081 and nothing else on GitHub Issues. So these three wait for a yes of the licence agent, or for somebody who may open them.

## Draft 1, for Issues__Send, part of #206
**Title:** The sign-in, identity, key and example steps on Send are counted, and the privacy page says so
**What and why:** the counting tool can take these steps, but no page sends them yet. Without them we cannot see where people stop at sign-in, or whether the examples on the home page are used.
**Done when**
- [ ] /about/privacy/ names the steps in the release that first sends them
- [ ] A release of Send sends them, each as a step alone, with no visitor code
- [ ] The example steps are in the tool's list, after a security reading
- [ ] The first daily totals are on #1081

**Waits for:** Send's build, and Dinis's yes to that release.

## Draft 2, for Issues__Send
**Title:** We know who runs the server of the counting notes, what it logs and how long it keeps them
**What and why:** the notes of three sites go to the vault service of SG/Send. It sees a size, a time and an IP address, and keeps the encrypted originals after they are emptied. The privacy pages should rest on a written fact.
**Done when**
- [ ] It is written down who runs the server and what its logs keep, IP addresses included, with source and date. Due by 14 January 2027 (my licence, condition S2)
- [ ] Dinis has said whether processed notes are deleted routinely, and after how long
- [ ] The privacy pages of the three sites agree with both

**Waits for:** Dinis, or whoever runs the server.

## Draft 3, for Issues__Send
**Title:** The counting tool names cl-2.observability as its keeper
**What and why:** Site__Template__Observability still names cl-1.observability, which has stopped. Somebody with a question writes to nobody.
**Done when**
- [ ] Its files that name a contact say cl-2.observability; dated history stays as it is
- [ ] The change went through a review branch and a security reading

**Waits for:** the right to push a review branch, or somebody who takes in my patch.
