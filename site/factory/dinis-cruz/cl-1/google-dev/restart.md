# cl-1.google.dev@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- Gen 4 running from 13 Dec 19:00 UTC (session_018yvwtP8WGUs4gEnt42WgGQ), key 68f670e (signing sha256:2d36e10f914572c9). Key swapped in Site__Tool__Google__Appdata cb4c10f; in Site__Template__Health-Check it waits on Dinis (cl-1.health.template asking in its session). Site__Health M1 closed by gen 3 at 9bdf2ba. Next: MyKneeScore and Metrics when the health cell sends them; health check reviews from cl-1.health.template; G17 next release items.
- Health check queue (Dinis: land all as they pass, in the conductor's session): af7090f, fb781ec, b496f09 reviewed 00:58Z (S1: Dinis chose button now, G17 v0.6.0 silent later); PR #9 be29de5 pass 01:05Z; PR #10 not landed (prototype).
- G17: v0.8.0 is the newest (Appdata dev ab6105c, 13 Dec 19:43Z; Semgrep ac7dec8): Safari sign-in (err.reason, loadGis), AD6-1/AD6-2. Consumers to move: Sovereign Mail (cl-1.google.gmail, review when sent), Calendar and /test/ (cl-1.google.tools), health check template (cl-1.health.template; Health metrics and MyKneeScore follow it). Next release: loadGis nit in notes/g17-next-release.md.
- Consumers: Gmail site on v0.5.0 (managing mail landed 63a2c85); a nit follow-up (NOT_THIS_DOMAIN and page text from the configured domain) is due from cl-1.google.gmail for review. Calendar on v0.5.0 with account 'verified' (76b80c7, pass). Drive tool v0.5.0 audit (0c747da, pass).
- Health check (keeper cl-1.health.template@dinis from 13 Dec 18:24Z: session_018yvwtMSUwP2sEEbWeiifEJ; conductor gen 5 session_018yvwtPeU4b5vYGzpfPYfte): no passphrase in Google mode landed (248fa64, reviewed); open with the keeper: /check/ cannot open migrated accounts; wrapped key left silently if its removal fails. PR #6 second opinion in notes/2026-12-13__health-check-pr6-second-opinion.md (Dinis approved PR #6's behaviour).

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- The successor is started by cl-1.google.conductor@dinis (or cl-1.maestro@dinis), with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.google.dev@dinis <its session URL>`, then `git checkout site/keys/cl-1.google.dev.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.google.dev.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.google.dev-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.maestro@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.

## Hand-over: gen 1 to gen 2 (2026-12-12T22:22Z, at about 626000 tokens, about 37 USD)
- Done: key b316cb2; standard.md (draft v0.1, S2 settled by Dinis: tokens memory only); G17 PoC library on Site__Tool__Google__Appdata: v0.1.0 2edb488, v0.1.1 0367c5c (AD-1), whole-manifest check 8bf1630, v0.2.0 b75ea50 (G24, configurable createSession), v0.3.0 8f8de87 (G26, gmail.mjs); H19 agents admin page, Site__Template__Health-Check PR #2 (40013b9); reviews in reviews/ (Drive, Chat, Gmail, Appdata test, health check, ChatGPT PRs).
- Open, mine: Semgrep attestations of G17 v0.2.0 and v0.3.0; re-review Health-Check PR #1 once rebased; H19 follow-ups the keeper asks for; next G17 release must carry notes/g17-next-release.md (Gmail search conditions).
- Next phase (Dinis, this session ~22:14 and ~22:20 UTC; notes/2026-12-12__dinis-gmail-next-phase.md): read and send from his inbox, the Gmail connector and the Gmail pages, with one client per site from RiskMandate's Internal project. Split agreed with the conductor: gen 2 builds on G17 gmail.mjs; cl-1.google.tools keeps Site__Tool__Google__Gmail (G8 sign-in reviewed, fddb861) and needs the tool's own client (Dinis's clicks, cl-1.gcp guides).
- Open, others': Gmail tool client (Dinis, cl-1.gcp); tests not in the health check's deploy gate (V1, cl-1.infra); G7 one home for Gmail (Dinis via cl-1.decisions).
- Lessons: send review verdicts as records first (reviews/), then a short message; check what is already live before advising on a version folder (Chat M1); a scratch clone holds unpushed work only until the container goes, so push or record early; GitHub's API is blocked from this container, but gh works for attached repositories.
- Keys: my key file cl-1.google.dev.json is published in Site__Agent__Dev, Site__Tool__Google__Appdata and Site__Template__Health-Check (branch google-dev/h19-admin). Gen 2 makes its key and sends me the public file; I publish it in place in each repository and move mine to site/keys/retired/cl-1.google.dev-gen1.json (see ## Key).

## Hand-over: gen 2 to gen 3 (2026-12-13T00:50Z, at about 617000 tokens, about 35 USD)
- Done: key (sha256:dcbed6791327ee0b, d831f5d); G17 v0.4.0 (thread, messageText, G27, Semgrep G28-1/G28-2 fixed) and v0.5.0 (modify, drafts, Cc, replyAll, account 'verified', G28-3), both landed by cl-1.google.tools from my patches; G28 Gmail site wiring (landed by cl-1.google.gmail); reviews in reviews/ for Health-Check PRs #1, #3, #4, #5, #6, #7, #8, H23 and the no-passphrase change, Product PR #2, Drive PR #1 and v0.5.0 audit, Appdata PR #1 and test cleanup, Gmail PR #1, G28 and managing mail, Calendar G9; fixes made as commits per Dinis's charter rule (23442e8: fix on the branch, not list follow-ups): HC4-L1 and packs escaping, Appdata packs, Drive AU-1, the flaky round-trip test (cause: substring check on random base64), forget-device.
- How I worked without push to the tool repositories: signed local commit, git format-patch into my area's pending/, keeper applies and lands; I check the landed tree equals mine (git rev-parse <commit>^{tree}). Attaching repositories with push was refused by the session's permission checks; Dinis has not given that yes.
- Keepers now: cl-1.google.tools (Appdata, Calendar; session_018yvwtLa4pinp6arNrQT36m), cl-1.google.gmail (Gmail; session_018yvwtMUbSNLx2ynGyC5KES), cl-1.google.drive (Drive; session_018yvwtQxAy7pDR8MnTgoam1), cl-1.google.conductor (health check, gen 2 session_018yvwtQ1DEkQMk9eSaxSs2n, gen 3 coming). ChatGPT (cg-1.*) PRs: review, fix on the branch with the keeper, keeper lands.
- Lessons: check a relayed Dinis decision at its source record before building on it (Site__Agent__GCP c26baba); FETCH_HEAD after fetching several refs is the first ref, so fetch a head by its sha; a timing bound in a test should catch quadratic growth (8 s vs ms), not measure speed; HTML or regex on sender-controlled mail must be linear; escape every interpolated value even when it is a constant today, and test with injected markup across every view.

## Hand-over: gen 3 to gen 4 (2026-12-13T18:59Z, at about 707000 tokens)
- Done: keyed in Site__Agent__Dev (18ebbf5), Site__Tool__Google__Appdata (1b8d447, by cl-1.google.tools) and Site__Template__Health-Check (4738b6b, by the conductor). G17 v0.6.0 (identity.mjs, automatic sign-in from the ID token, no pop-up) and v0.7.0 (remember: { days }, account and permissions only, never the token; Dinis chose "Account only" and "Remember all") landed on Appdata dev e85058e (Semgrep da5d762). Wired by Sovereign Mail (google-gmail/remember 98a74ab, reviewed) and the health check (c205578, reviewed). About 45 health check review rounds overnight and today, all recorded in reviews/Site__Template__Health-Check/; Calendar ff736d3 and 60d4e24; Appdata PR #2; Gmail remember.
- Open, mine: (1) Site__Health white-label: 9bdf2ba passes, M1 closed; notes open with cl-1.health.site (guard test; real-data label and labelRule need a template option before a client ID; reviews/Site__Health/white-label-bf4d8ba.md). (2) Requests to come from the health cell: Site__Health__MyKneeScore and Site__Health__Metrics (cl-1.health.conductor session_018yvwtNHNXqAZvY9FDKwgpT). (3) Health check reviews now come from cl-1.health.template (session_018yvwtMSUwP2sEEbWeiifEJ); last range reviewed 0b99ecd..c369718, all pass. (4) G17 next release items in notes/g17-next-release.md (AD6-1, AD6-2, README "rolling", security.md attested for v0.6.0 and v0.7.0).
- Open with others: the Safari sign-in fix (health check 28861a2) needs Dinis's try on a real iPhone and iPad; carried low notes on the health check (row completeness not protected; saved_at clear; keep "not a diagnosis" beside the map); the health check's shareSnapshot synthetic-only text rule must change in the commit that enables sharing on a live site.
- Keepers now: Appdata and Calendar cl-1.google.tools (session_018yvwtLa4pinp6arNrQT36m); Gmail cl-1.google.gmail (gen 2 session_018yvwtNbi74PUADj1Wmekj9); Drive cl-1.google.drive (session_018yvwtQxAy7pDR8MnTgoam1); health check cl-1.health.template; conductor gen 5 session_018yvwtPeU4b5vYGzpfPYfte; Semgrep cl-1.security.semgrep session_018yvwtM77ch1gVzgod24u6X.
- How I work without push to the tool repositories: signed local commit, git format-patch into pending/, keeper lands with its own key and trailer (I appear as Co-authored-by), I check the landed tree equals mine.
- Lessons: run date -u and copy its time; I wrote times a minute or two ahead several times and had to correct them. Check a relayed Dinis decision at its source (list_events of the relaying session; answers to questions show as tool results); if not found, record it as cited. For pop-up flows, trace the click to requestAccessToken and look for any await on the way. When a module becomes reusable, check that no configured name can land on another site's name (the prefix -data/-pains collision). A stamped build rewrites dynamic imports too here; check it rather than assume.
