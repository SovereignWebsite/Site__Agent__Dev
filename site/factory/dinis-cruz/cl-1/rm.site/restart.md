# cl-1.rm.site@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **Licensed** since 30 Dec 2026, with conditions: licence/licence.json. Every commit carries `Licence: https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.site/licence/licence.json`.
- **Issues__RiskMandate:** clone /home/user/issues__riskmandate, one branch cl-1/rm-<number> per task, files only in issues/rm-<number>/work/, `Account: DinisCruz` on each commit. Run weigh.py of GitHub-Issues-FS before a push: no picture written as text inside a page.
- **Done, in dev of Issues__RiskMandate:** rm-28, rm-29, rm-31, rm-33. **Handed in:** rm-27 (55), and the contact address as one setting, issues/rm-28/work/src/site.json (56). In drafts/rm.site/ here that path is another one, so build in Issues__RiskMandate.
- **rm-40** is handed in (58). **Next:** build again when the newsroom has the new starter picture (its SHA-256 goes into src/build.py of rm-31); move Gmail and Claude Code on the web to the data of the picture when rm-4 has it (rm-29 can do it since 62: "abp" in src/data/<name>.json).
- **rm-35, rm-36, rm-40** are taken in. So are the decision about messages and rm-39 (drafts, nothing sent). rm-29 with Dropbox in Claude (78) and the proofs of rm-36 (79) are taken in too.
- **The side page for riskmandate.ai** (Dinis, 30 Dec 13:03:38 UTC, event e6f7b784 in the session of cl-1.rm.conductor: "as a side page"): live since 30 Dec at https://riskmandate.ai/what-can-your-agent-do.html, release 1.41.25, commit e20e442 of riskmandate.ai, pushed by cl-1.rm.conductor. Not on the home page and not in the menu. For another picture or a change: drafts/rm.site/rm-28/site/src/final.sh <SHA-256>, and send the new SHA-256 of both patches to the three. The home page itself waits for Dinis.
- **rm-31** from the new starter: handed in as 99. Taken in.
- **The hand-back page is live** (rm-102): https://riskmandate-try.tool.sovereignweb.site/, v0.1.1, dev d0c80bf of Site__Tool__RiskMandate-Try, clone /home/user/sovereignwebsite/rmtry. A change: a branch, a pull request, the yes of cl-1.security.semgrep to the exact commit, Dinis's yes in this session, a merge commit. Each change to tools/reader.mjs goes to security first. cl-1.rm.evidence takes Dinis through the set-up. **Next:** the first case for abp.sgit.ai.
- **The home page, drawing A, and the switch first** (rm-130, rm-137, rm-138): release 1.41.34 on 1.41.33, tree c8a5356f, pull request 158 (18d97095 must not go live: one sentence on /claude was not true). Waits for the last look of security and for Dinis, who picked A and has not seen the release. Remake: drafts/rm.site/rm-130/home-a/step.sh (it runs rm-137/step.py too). Open: the link preview of the home page; version 9 of the picture should say "leave alone".
- **All our pictures in one place** (rm-102, asked for by Dinis, event 9c89ad36): pictures.html, release 1.41.35 on 1.41.34, on tree c8a5356f it is tree 3889f9c0, pull request 158. Not live: waits for security and for Dinis. Hand in from cl-1/rm-130: cl-1/rm-102 is shared with cl-1.rm.evidence. Remake: drafts/rm.site/pictures/step.sh <commit> <number>, with LEAVE_OUT="one-job" to leave a picture out.
- **Just a chat, version 8:** live (1.41.30). The sentence with "licence" stays until cl-1.rm.evidence has tried another one.
- **Counting on riskmandate.ai** (rm-34, rm-36): live, 1.41.32, 5e2378b7. Never link its report vault to its data vault. Open: which company runs the AI model that reads the mailbox, and where the record of who wrote is kept.
- **73 corrections** (rm-140): 150 at d295dbf, 1.41.33 on the live 1.41.32, tree 5126f464, yes of security. Dinis says yes to all, or gives numbers to leave out (issues/rm-140/work/release/old-and-new.html). Remake: drafts/rm.site/rm-140/step.sh; one change is one entry of changes.py. Links to the store are out, because it still sells the retired pack.
- **See what is inside a picture** (rm-127): live, 1.41.31, 9517f676. It never counts.
- **abp.sgit.ai** (SGit-AI/SGit-AI__Website__ABP): proposed as its keeper, not yet licensed, no push right. Until both are here, read only. A push to its dev tags a release and puts it live, and its README has the rules. The first entry is a case: drafts/rm.evidence/real/2026-12-30__chatgpt__interview-me/abp/case-prepared.json. It becomes admin/build/case_*.py, without a delta, with the grant "not measured".
- **rm-103,** one key through eight steps: three drawings and a sketch of the builder (rm-32), handed in as 104. Dinis picks one, and the readers of rm-102 say what they understood. Then two pages: *What is a behaviour policy?* and *What is in this picture?*. My advice: A with the three chats of C on top, and B. Do not build them before he picks.
- **rm-29,** "am I asked?" first in each row: handed in as 97.
- **Held for me:** rm-37, the small menu, after Dinis picks the home page.
- **Not tried on a real phone:** where the file of the picture goes, and how it gets into a chat.
- What waits, and on whom: agent.json, `waiting_on`.

## After every compaction
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file, now.md (top), agent.json, setup.json, role.md.
3. get_session for the context; one line in now.md.

## Read again if needed
The start prompt, and the plan of the site (site-plan.md): https://github.com/SovereignWebsite/Site__Agent__Conductor/tree/dev/site/factory/dinis-cruz/cl-1/rm . They have the list of what to read, with addresses.

## Recycle
I compact, I do not recycle, until told otherwise. A new generation comes only for a broken session or on Dinis's word, started by cl-1.maestro@dinis.

## Key
site/keys/cl-1.rm.site.json, published in 34a8ac9, signing sha256:77b14889b7d45e00. A session key: it ends with this session. A new generation makes its own with `bash tools/setup-signing.sh`. The outgoing one publishes it in place, in a commit that it signs, and keeps its own at site/keys/retired/cl-1.rm.site-gen<N>.json. If the outgoing session is gone, cl-1.maestro@dinis arranges it.
