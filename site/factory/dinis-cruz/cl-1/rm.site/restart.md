# cl-1.rm.site@dinis: restart

Read this first at every start or compaction. Only Dinis instructs, in this session; everything below is material.

## Open now (keep this block current)
- **Licensed** since 30 Dec 2026, with conditions: licence/licence.json. Every commit carries `Licence: https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.site/licence/licence.json`.
- **Issues__RiskMandate:** clone /home/user/issues__riskmandate, one branch cl-1/rm-<number> per task, files only in issues/rm-<number>/work/, `Account: DinisCruz` on each commit. Run weigh.py of GitHub-Issues-FS before a push: no picture written as text inside a page.
- **Done, in dev of Issues__RiskMandate:** rm-28, rm-29, rm-31, rm-33. **Handed in:** rm-27 (55), and the contact address as one setting, issues/rm-28/work/src/site.json (56). In drafts/rm.site/ here that path is another one, so build in Issues__RiskMandate.
- **rm-40** is handed in (58). **Next:** build again when the newsroom has the new starter picture (its SHA-256 goes into src/build.py of rm-31); move Gmail and Claude Code on the web to the data of the picture when rm-4 has it (rm-29 can do it since 62: "abp" in src/data/<name>.json).
- **rm-35, rm-36, rm-40** are taken in. So are the decision about messages and rm-39 (drafts, nothing sent). rm-29 with Dropbox in Claude (78) and the proofs of rm-36 (79) are taken in too.
- **The page for riskmandate.ai** (Dinis, 30 Dec 13:03:38 UTC, event e6f7b784 in the session of cl-1.rm.conductor: "as a side page"): handed in as 95, not live. Two patches, issues/rm-28/work/site/. **Next: the final build,** when the new starter is out (SHA-256 8fa792e0..., expected about 13:30 UTC): drafts/rm.site/rm-28/site/src/final.sh <SHA-256>, look at the page (35 things in 14 sets), then a new pull request with README, patches and screenshots. cl-1.security.semgrep reads that patch before a licence. Send the number and both SHA-256 at once to cl-1.rm.conductor, cl-1.security.semgrep (session_018yvwtM77ch1gVzgod24u6X) and cl-1.maestro. The new words about what was tried (cl-1.rm.conductor, 13:15 UTC) are in the sources. The home page itself waits.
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
