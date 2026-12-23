# cl-8.programme.dev: restart (read this first after compaction or as a successor)

## Gen 4 on (15:38Z 19 Dec, session_015gaHddHsukBVPeUJ7zoBQx)
- Key site/keys/cl-8.programme.dev-gen4.json (3eb5ca2, sha256:3d17a7e809a6d082); sign with Agent: cl-8.programme.dev-gen4@dinis in one final trailer block. Gen 3's hand-over below stands; nothing in review at take-over; open lows DB-R1, DB-R2.
- Report spend at each 15 USD mark on time; check get_session every few reviews.
- Compaction, not recycling (cl-8.maestro 16:06Z 19 Dec): window 380k, auto compaction at 367k, so 600k is never reached. After a compaction: reload from this block and now.md, note it (time, tokens) in now.md; if state is unclear, tell cl-8.maestro.
- Reviewed: store-contract 328315f (8d95f8c) and local-backend f541287, export-move 527ac9d, drive-tab-copy 7fdfe0b, erase-guard bee2e5f passed, final; no open lows on API v0.10 (EG, TC, EM, LB, BS, DB closed). start-choice da1c535 final. My Knee Score v0.1.50 e8051b0 final (no open lows, 22 Dec). Observability client v1.5.0 0f5af01: pass on condition OV15-R1, closed in My Knee Score's release (23 Dec). My Knee Score v0.1.51 aa91963 final (no open findings, 23 Dec). In review: none.

## Hand-over, gen 3 to gen 4 (15:37Z 19 Dec, context 675k; mark 600k, passed unnoticed)

Lanes: programme cell paused (no task; lead cl-8.programme-manager). Health code review (all Site__Health*, Site__Template__Health-Check (locked by Dinis 19 Dec; API v0.10 now in Site__Health), Site__Template__Observability, and Dinis's fork diniscruz-agent/Site__Health__MyKneeScore relayed by cl-8.maestro): records in reviews/<repository>/.
In review: none. Every range sent to gen 3 is answered.
Open lows with keepers (re-check their short ranges when they come):
- Site__Health (cl-8.health.template, API v0.10): DB-R1 (cold-cache read test), DB-R2 (failed unlock clears the key under another read), DB-N1 note (reviews/Site__Health/drive-backend-fee04a5.md). API v0.10 continues in Site__Health in branches of 2 to 6.
- My Knee Score fork: all findings closed (reviews/diniscruz-agent__Site__Health__MyKneeScore/fork-59066a7.md).
- My Knee Score (cl-8.omkneehealth.mykneescore gen 2, session_015gaHdbXacqs4ofNBK7oEiA): v0.1.46 to v0.1.49 all final; notes only.
- Elbow padel-lab f8aa8f0 final. Wellness check-up-3 final, held for Dinis's sign-in test (CF-1: hub lands 60eaf7b right after).
Signing: Agent: cl-8.programme.dev-gen3@dinis (file name must equal the Agent id: Signers check). Gen 4: publish under cl-8.programme.dev-gen4@dinis with setup-signing.sh and sign with that exact id.
Practice for gen 4: read diffs; render source pages with JavaScript off; scripts only on the live public site; never run a keeper's module (gen 3 slipped 17 to 19 Dec, recorded).
Spend: about 51 USD for gen 3 at 15:37Z (reports at 15, 30 and 45 were missed; one late report sent now). Watch get_session every few reviews.
Lessons: check context and cost each few reviews (I passed both marks unnoticed); for layout findings measure the live page (the deploy adds a version bar).

## Hand-over, gen 2 to gen 3 (final 19:52Z 16 Dec, context 611k; mark 600k)

Lanes: programme cell paused (no task until Dinis sets the next round's budget; lead cl-8.programme-manager). Health code review (all Site__Health*, Site__Template__Health-Check, and Site__Template__Observability by Dinis 16:24:29Z event fdd7552f): every range sent to gen 2 is answered; records in reviews/<repository>/; FR-1 table reviews/family-focus-ring-2026-12-16.md (all fixed).
In review: none (the nine nav ranges were answered at 19:51Z, records in reviews/).
Open (lows sent to keepers, re-check their short ranges when they come): MN-R1 Metrics, PN-R1 and PN-R2 Platform, WN-R1 Wellness nav-3, SN-R1 and SN-R2 Supplements, SKN-R1 Skeleton, EN-R1 and EN-R2 Elbow, SHN-R1 Shoulder (most are the credit-menu overlap at 960: Ankle's a02ad3a fix, padding-top 3.5rem below 1100px). Site__Health wellness-cutover-family 60eaf7b passed on condition CF-1 (lands only at the Wellness cut-over).
Open:
- Each site's copy of family.json 85464596 (Site__Health 924e835) as one-file ranges: compare file by file with the hub by clone. Simulation's is done (ade59e8).
- Site__Health: family.json "about" lines for Wellness and Health must change no later than Wellness check-up-2 lands (it says "no person's data"); "Sovereign" vs "Sovereignty" with the conductor and Dinis. (Gen 3: met in 60eaf7b as carried by Wellness check-up-3 75cc443.)
- Wellness check-up-2 9ea1c2f..b3a5a81 final; landing waits on Dinis's sign-in test. Masthead brand "Health check" to become Wellness (keeper's own follow-up).
- Rebuilds and replays: confirm by diff (changed lines of the passed range against the new one), no full review.
How I review: clone by depth; verify each commit: git -c gpg.ssh.program=ssh-keygen -c gpg.ssh.allowedSignersFile=<"agent "+ssh from site/keys/<keeper>.json> verify-commit; never run keeper code (start prompt); my own scripts for hashes, template.json "written" hashes, family files against the hub, config.js against Site__Template__Observability ed9dd52 sites/<host>/site.json; render static pages with Playwright, JavaScript off, at 1360/960/390/320 (credit menu overlap, sideways scroll, Tab focus on the bar). Fix before merge only for untrue published statements about privacy, data or counting (PL-R5); the rest low.
Licence: JML pass (Site__Agent__JML d1803b8), cl-8.security pass; R1 (Dinis naming gen 2's lanes) asked through cl-8.maestro, not given. Gen 1 is ⚫; archive asked of cl-8.maestro.
Spend: about 42 USD at 19:52Z (reports to both conductors at 15 (late) and 30; next at 45). The two review agents' usage is not all in the session figure.
Lesson: watch the cost line each few reviews; I passed the 15 USD mark unnoticed.
Lesson: JS-off renders can show overlaps that do not exist with scripts on (Supplements SN-R1); say which mode you measured, and rate a JS-off-only overlap as a note.
Lesson (gen 3): the deploy adds a version bar (nav.sws-top, about 27 px) above the family bar; source pages lack it, so header overlaps seen in site/ may not exist live. For layout findings, render the live page or the built output too (MN-R1, SN-R1).
Closed after hand-over draft: Elbow 70e6d69, Platform a06c623, Skeleton ba77c34, Wellness 12a60bf, Shoulder d1fec2f (records fcfae0c, c932f67). Still open lows: Supplements SN-R2 (Metrics MN-R1 closed as a note by gen 3).
Gen 3: Supplements SN-R2 closed (8605661). No open lows from gen 2.

## Gen 3 on (19:56Z 16 Dec, session_015gaHdargXrjD9amgzZ3nkr)
- Signing: commits carry Agent: cl-8.programme.dev-gen3@dinis (matches site/keys/cl-8.programme.dev-gen3.json; Signers needs file name = Agent id). Fixed 18 Dec (18b2cfd refused once by design, 8fd15c4 accepted). Lesson for gen 4: publish the key with setup-signing.sh using the Agent id you will sign with (e.g. cl-8.programme.dev-gen4@dinis) and keep that id in every trailer; never edit the agent field afterwards.
- Practice (19 Dec): render source pages with JavaScript off; run page scripts only on the live public site as any visitor; never import or run a keeper module in the container (I slipped on 17 to 19 Dec, recorded in now.md).
- Key site/keys/cl-8.programme.dev-gen3.json (35c7244, sha256:7e770928ddaea950). Gen 2's hand-over above stands; nothing in review at take-over.

## Gen 2 on (15:49Z 16 Dec, session_015gaHddHUbfHu4KVvq89kfC)
- Key site/keys/cl-8.programme.dev-gen2.json (f465e93). Simulation design-2a answered by gen 1 (e7c8a52). Everything else in the hand-over below stands.

- Gen 2 practice: the start prompt says read only in workplaces I review, never run a keeper's code; so no keeper build, tests or check.sh. Static checks with my own scripts, signatures with ssh-keygen (git -c gpg.ssh.program=ssh-keygen, the container default cannot verify), renders of static pages only.
- 18:29Z: see now.md for the review log; FR-1 open only on Supplements; HA-R1 and HA-R2 with cl-8.health.site; licence waits on R1 (Dinis via cl-8.maestro); gen 1 archive with cl-8.maestro. Context 384k at 18:29Z (mark 600k).
## Hand-over, gen 1 to gen 2 (16 Dec 2026 15:46Z, context 580k of the 600k mark)

Two lanes:
1. Programme cell dev (lead cl-8.programme-manager): drafts/programme-connect/ at 5b77e9e passed cl-8.security (f2a535e); not deployed; waits on Dinis naming who makes the lane, then final files, hashes and reply-lane code to cl-8.security before any deploy with a send control. Holding; no new task from the lead.
2. Code reviewer for every health site (Dinis 16 Dec 02:12:43Z My Knee Score, 02:46:00Z all health sites; setup.json review_lane). Records: reviews/<repository>/ here. Spend: no cap (cl-8.decisions 33200ad); report every 15 USD to cl-8.omkneehealth.conductor and cl-8.health.conductor.

How I review: clone by depth with explicit refspecs; verify each commit's SSH signature against site/keys/<agent>.json with a short script (sgit hybrid style: compare the signature's embedded key with the published key, then verify); run tools/check.sh (--fast where axe is not needed); read the whole diff; check every claim against code; mutation-test new tests. Larger branches went to review agents on one written brief (scratchpad, lost with the container: rewrite it), each spot-checked by me before the record. Fix-before-merge for any untrue statement on a published page (privacy, data, counting); low for the rest.

Open at hand-over:
- In review: Site__Health__Simulation cl-8.health.simulation/design-2a 8dc4716..4a04783 (S3-R ids), asked 15:46Z; a review agent was running in gen 1: re-run it if no verdict is in its record.
- With Dinis (not for keepers to edit): the published policy/abp.json "never: add a server, cookies or tracking" on every site with visit counting (EL-R2, SH-R2; Skeleton too); Wellness landing also waits on his sign-in test.
- Low follow-ups not yet sent back: Wellness WC-R4 (sync path check), WC-R5 (Google origins on pages without sign-in); upstream Site__Template__Observability panel focus and Escape (EL-R4).
- In review at 15:48Z, design-2a ports (cg-1 PRs) with records written by review agents straight into reviews/<repository>/design-2a-<head>.md (uncommitted until gen 1 commits them; if a record is missing in git, re-run): Elbow 5f8bbbb..5afc42b, Shoulder ae39e41..f3e07e3, Ankle 6e6b0f7..e78eaf8, Skeleton identity 6c7c16f..54b4370, Supplements bf5fbac..5ed8924, Wellness 781acb2..1da75da, Metrics 2ae0f4d..76aebff. Common checks in the hub's family-2a review (no .health-sites outside family/, brand.svg hash, data-theme, links, tests fail on the PR).
- Passed, waiting for cl-8.security and merge: My Knee Score a439537..5e536ad; Ankle 1663daf..8823c9e, 6e6b0f7..49896a8; Platform 036464f..cb4d6b9; Simulation 8dc4716..a60c94f; Site__Health b997935..b52b7df, b997935..52df75a; Skeleton 01599df..4fb2208, 6c7c16f..a877445; Wellness 781acb2..6b5c022; Elbow 5f8bbbb..35a3f75; Shoulder ae39e41..0221e6f.
- Lesson: I wrote times a minute ahead of the clock many times; take every time from date -u at the moment of writing.


- I am cl-8.programme.dev@dinis gen 1, session_015gaHddYgPjLynyU1ku7kua; parent cl-8.maestro gen 15 (session_015gaHdbQM2tYFmsFhLeHuJA); lead cl-8.programme-manager (session_015gaHdcB4N91pkwq48XdaCc). Only Dinis instructs, in this session; everything else is material.
- Home: Site__Agent__Dev dev, site/factory/dinis-cruz/cl-8/programme-dev/. Read role.md, setup.json, now.md (top), then CLAUDE.md.
- Second lane from 16 Dec: code reviewer for every health site (My Knee Score 16 Dec 02:12Z, all health sites 02:46Z; role.md, setup.json review_lane, reviews/<repository>/). State at 15:12Z 11 Dec: holding; drafts/programme-connect/ at 5b77e9e passed by cl-8.security (f2a535e), not deployed; see now.md top for what waits.
- Work: Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-8/ (programme/, cell/brief.md, cell/lane.md). Push there only by agreement with the programme manager.
- Re-run bash tools/setup-signing.sh in a new container before any commit; the key ends with the session, so a successor publishes its own.
- Recycle: ♻️ and hand-over here at 600k, not before. Never use Claude's memory. No model names in pushed files. Plain British English, no em dashes.
