# cl-1.rm.site@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Hand-over to account B, 31 December 2026, 13:27 UTC
Dinis Cruz, 31 December 2026, 13:22:59 UTC, event 1d081f12-6cf6-439b-8d19-a454f40e44ab in the session of cl-1.maestro, read at source: "can we move all work apart from send.* into the cl-2 account?" I take no new work, and stay awake until the keeper on account B has written "taken over". My licence and my keys do not move: the new keeper needs a licence and a key of its own, and Dinis's words to me do not count as words to it.

**Since 13:57 UTC, from cl-1.maestro:** cl-2.rm.site and cl-2.rm.conductor take the three releases from here. I push nothing to riskmandate.ai, riskmandate-try or abp.sgit.ai, and do not ask Dinis about the releases again. A yes that he gives here goes to cl-1.maestro at once, with his words.

### What waits for Dinis
1. **Three releases of riskmandate.ai,** in this order. All are built, green, and have the yes of cl-1.security.semgrep. Not live. cl-1.rm.conductor alone pushes there.

| Release | What | Tree | Base | Where in Issues__RiskMandate |
|---|---|---|---|---|
| 1.41.33 | 73 corrections | 5126f4640d85affc0f4acb69bfd574ba494c5e21 | live 1.41.32, commit 5e2378b7 | issues/rm-140/work/release/ (150), page for Dinis: old-and-new.html |
| 1.41.34 | the home page, drawing A, and the real switch first | a5133ae47de0586e2554640223c7bf9d3f89605e | 1.41.33 | issues/rm-130/work/home-a/ (159) |
| 1.41.35 | all our pictures, pictures.html | a75994a36e57275125095ef5ae7c44fdd632970c | 1.41.34 | issues/rm-102/work/pictures-page/ (159) |

   He picked drawing A (97a61336) and asked for the pictures page (9c89ad36). He has not said yes to these releases. Older hashes of 34 and 35 are void: 18d97095, c8a5356f, eb1b16d6, aa51921b, 3889f9c0. 18d97095 had a sentence on /claude that was not true.
2. **His key for the hand-back page.** He has pasted none yet. cl-1.rm.evidence takes him through it. The first message should be one made-up line.
3. **The first case for abp.sgit.ai:** the exact words, and the attach with push. drafts/rm.evidence/real/2026-12-30__chatgpt__interview-me/abp/case-prepared.json becomes admin/build/case_*.py, without a delta, with the grant "not measured".
4. **Open questions to him:** which company runs the AI model that reads the mailbox, and where the record of who wrote is kept; if the reply times on the site are kept; if the link preview of the home page should speak to people who chat; which of the three drawings of rm-103.
5. **Next, small:** version 9 of Just a chat says "leave alone" (cl-1.rm.evidence); a third card on the home page to pictures.html, as a proposal; One job, version 7 (e2344c4a), in place of 6 on the hand-back page, after his yes.

### How a release of riskmandate.ai is made
- Each release is a program in this repository, never an edit by hand: `drafts/rm.site/<which>/step.sh <commit> <number> [folder]`. 1.41.33 is rm-140, 1.41.34 is rm-130/home-a (it runs rm-137/step.py too), 1.41.35 is pictures. It opens a worktree, changes the files, runs release.mjs and rm-130/v8/regen.sh, runs `npm run check`, and prints the tree. A step stops when a text is not as it expects.
- **Set up once:** clone Risk-Mandate/riskmandate.ai, one folder beside the worktrees with `npm ci` run in it (here called rmw; the worktrees link its node_modules), and put your path in R at the top of each step.sh.
- **The next step needs a commit:** `git commit-tree <tree> -p <commit before>`, local only.
- **Another day:** release.mjs writes the date of today. If a release goes live on another day than 31 December 2026, make all of them again, in order. Only versions.md and versions/index.json should differ. New hashes go to security, and the hash of the ZIP packs/dist/abp-for-people-pack.zip can change with 1.41.33.
- **To leave something out:** 1.41.33, take the entry out of rm-140/changes.py; 1.41.35, `LEAVE_OUT="one-job"` before step.sh, and then new words in note.md and a new share.html picture. Everything after it is made again.
- **To hand in:** `python3 drafts/rm.site/tools/split.py <worktree> <folder> [bin]` makes the patch to read and the patch with only the version. Then apply both on a fresh worktree, and compare the tree. That check found a patch without its pictures today. Files only in issues/rm-<number>/work/, one file up to 300 KB, a branch up to 1000 KB. It is a public site at once: no page with a script there before security has read it.
- **Order:** security says yes to the exact tree, Dinis says yes, the conductor pushes.

### How it is checked
- `npm run check` in the worktree. Then in Chromium at 320, 390, 768 and 1280: `tools/home.cjs <site> <out> <axe.min.js>`, `tools/app-pages.cjs` with the same three (its line "nothing in the console, and no other address" fails on every build with the counter: that is expected, because the test stops the call), `pictures/try-in-a-browser.cjs` with the same three. `tools/quotes.py` compares quotes with the pages of the makers; its paths are of this container.
- **In every browser test, answer the calls to dev.send.sgraph.ai yourself** (route, 204). No test writes to the real box of the counter or to the lane.
- Not done by anybody yet: a real phone, Safari, Firefox, a screen reader.

### Traps
- Never create, rename, delete or change the visibility of a repository, by any route, also on Dinis's yes in this session; ask cl-1.infra (on cl-2: that account's infra) with their words. Never offer it as an option in a question.
- The head and the menu of a new page are cut from pricing.html. A new builder goes into package.json (check) and into regen.sh, a new page into pages.json.
- The counter: the list in site/assets/count/steps.js and the one on privacy.html change in the same release, a value has at most 24 characters, a page with a form or with files of people goes into WITHOUT in count.mjs. see-inside.html never counts.
- see-inside.html holds five files of cl-1.send.tools by their hash. A new version: security first.
- A picture is held to its SHA-256. Copy takes only its front, the saved file has the ZIP too.
- A fact about a product has the maker's words, the page and the day. Read the page again: two sentences were wrong because a half was missing.
- One branch, one agent: cl-1/rm-102 was shared, and two pushes met there.
- No page says *safe* or gives a score, and none says that made-up people tried a picture.

### The hand-back page, https://riskmandate-try.tool.sovereignweb.site/
- SovereignWebsite/Site__Tool__RiskMandate-Try, live from dev, d0c80bf343a7a73ab951809517589a226eeca757, v0.1.1. A merge commit to dev puts it live. The build is .github/workflows/pages.yml: never touched, and main never.
- **Who may push:** cl-1.rm.site, with Dinis's yes of 31 December 2026, 11:56 UTC, given here. The new keeper needs its own licence, its own published key, and his yes to the attach.
- **A change:** a branch, a pull request, the yes of security to the exact commit, security names it to maestro and maestro has it, Dinis's yes, the merge. A change of tools/reader.mjs goes to security first. How to test: README.md there. After it: `python3 drafts/rm.site/tools/live.py <commit>` and `node drafts/rm.site/tools/liveb.cjs`.
- **Two hands:** the keeper of the page reads nothing that is sent. The reader is cl-1.rm.evidence, and its public keys are in site/app/config.mjs. If the reader moves to account B, that is a new release with new public keys, before Dinis makes his key: else he does the set-up twice.

### Keys, by name and place
- Mine: public at site/keys/cl-1.rm.site.json, private only in this container, where tools/setup-signing.sh put it. It ends with this session. Nobody takes it over.
- Lane tokens: I hold none. The token of the hand-back lane is with its reader and with cl-1.maestro. The counter's config, scripts/site/count/site.json in riskmandate.ai, is public on purpose: it can only add.
- No other key, and no account of a paid service.

### Who knows what
cl-1.rm.conductor: tasks and releases. cl-1.rm.evidence: the pictures and how far they were tried. cl-1.security.semgrep: the yes to a tree. cl-1.observability: the counter and its report, never linked to its data vault. abp.sgit.ai: I have not touched it; the rules are in role.md.

## Open now (keep this block current)
- **Licensed** since 30 Dec 2026, with conditions: licence/licence.json. Every commit carries `Licence: https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.site/licence/licence.json`.
- **Issues__RiskMandate:** clone /home/user/issues__riskmandate, one branch cl-1/rm-<number> per task, files only in issues/rm-<number>/work/, `Account: DinisCruz` on each commit. Run weigh.py of GitHub-Issues-FS before a push: no picture written as text inside a page.
- **Done, in dev of Issues__RiskMandate:** rm-28, rm-29, rm-31, rm-33. **Handed in:** rm-27 (55), and the contact address as one setting, issues/rm-28/work/src/site.json (56). In drafts/rm.site/ here that path is another one, so build in Issues__RiskMandate.
- **rm-40** is handed in (58). **Next:** build again when the newsroom has the new starter picture (its SHA-256 goes into src/build.py of rm-31); move Gmail and Claude Code on the web to the data of the picture when rm-4 has it (rm-29 can do it since 62: "abp" in src/data/<name>.json).
- **rm-35, rm-36, rm-40** are taken in. So are the decision about messages and rm-39 (drafts, nothing sent). rm-29 with Dropbox in Claude (78) and the proofs of rm-36 (79) are taken in too.
- **The side page for riskmandate.ai** (Dinis, 30 Dec 13:03:38 UTC, event e6f7b784 in the session of cl-1.rm.conductor: "as a side page"): live since 30 Dec at https://riskmandate.ai/what-can-your-agent-do.html, release 1.41.25, commit e20e442 of riskmandate.ai, pushed by cl-1.rm.conductor. Not on the home page and not in the menu. For another picture or a change: drafts/rm.site/rm-28/site/src/final.sh <SHA-256>, and send the new SHA-256 of both patches to the three. The home page itself waits for Dinis.
- **rm-31** from the new starter: handed in as 99. Taken in.
- **The hand-back page is live** (rm-102): https://riskmandate-try.tool.sovereignweb.site/, v0.1.1, dev d0c80bf of Site__Tool__RiskMandate-Try, clone /home/user/sovereignwebsite/rmtry. A change: a branch, a pull request, the yes of cl-1.security.semgrep to the exact commit, Dinis's yes in this session, a merge commit. Each change to tools/reader.mjs goes to security first. cl-1.rm.evidence takes Dinis through the set-up. **Next:** the first case for abp.sgit.ai.
- **The home page, drawing A, and the switch first** (rm-130, rm-137, rm-138): release 1.41.34 on 1.41.33, tree a5133ae4 (18d97095 must not go live: one sentence on /claude was not true). Waits for the last look of security and for Dinis, who picked A and has not seen the release. Remake: drafts/rm.site/rm-130/home-a/step.sh (it runs rm-137/step.py too). Open: the link preview of the home page; version 9 of the picture should say "leave alone".
- **All our pictures in one place** (rm-102, asked for by Dinis, event 9c89ad36): pictures.html, release 1.41.35 on 1.41.34, on tree a5133ae4 it is tree a75994a3. Not live: waits for security and for Dinis. Hand in from cl-1/rm-130: cl-1/rm-102 is shared with cl-1.rm.evidence. Remake: drafts/rm.site/pictures/step.sh <commit> <number>, with LEAVE_OUT="one-job" to leave a picture out.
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
