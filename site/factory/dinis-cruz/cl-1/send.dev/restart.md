# cl-1.send.dev@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- 2026-12-24 ~17:20 UTC, gen 1, licensed (licence/licence.json). Context 756k before a compaction; Dinis's rule for this cell: compact, do not recycle.
- #385 (first screen is the box): done and joined by cl-1.send.conductor in send-46-join (my 4f1167e + account B repair 6f3bde7e). Waits for Dinis and the release. Follow-ups noted on #395 (send.js buttons before loadApi, drop gap on /send/).
- #280 step 1 handed in ~21:05Z: send-280-file-picture acf6ab7; conductor: 16 tests pass there, format copied to Issues__Send issues/send-280/work/file-picture/format-1.md, security reading it (may change format or the "whoever has it" default; conductor will say).
- #280: joined by the conductor as send-48-next 193c608b (v0.1.48). Leave send-280-file-picture as it is; security findings come via the conductor.
- #410: swap page up to d358315a (pair number per security) on send-410-key-card; security reads it.
- #410 done: v0.1.50 is the conductor's send-50-button 9fbc1dae (holds my e0ee724f; my 423738e0 not needed). Security round 60 passed.
- NOW v0.1.51 (conductor 01:05Z), new branch from 9fbc1dae, in order:
  1. DONE b85f855a on send-51-keys.
  2. DONE 7cb6a378 (/keys/ Make the picture; pictures: own on /keys/, told the conductor). Forced-failure test DONE 57b398b4.
  3. DONE 59f6ee02: a link and a picture, signed (CI green).
- 02:46Z 25 Dec, conductor: change of order. v0.1.51 is its own repair branch send-51-swap (c6d73ea4); send-51-keys becomes v0.1.52 (the conductor bumps it when joining; I do not). Merged send-51-swap in at 8e301e8a: title kept in home.js through send-stage, with its words 'Swap keys with somebody'.
- Account B's three DONE 77142bb1: /open/ passes a key card on to / (pass-on note 'card'/'answer'); 'You have them already' + 'Write to <name>'; More choices stays closed after the swap chose the person.
- v0.1.52 passed security (round 62), joined as send-52-join a528200d. v0.1.53 (conductor 04:12Z): branch send-53-dev from a528200d: items 1 to 3 pushed; item 4 (#348 swoosh) is a plan only, work/send-348/swoosh-plan.md, not to be built without Dinis's yes.
- 09:19Z 25 Dec: v0.1.56 joined by the conductor as send-56-join (my 90ea38ff, 744ec2c3; it changed the words in hand-on.mjs). send-56-tools is closed to me. 411 plan posted on Issues__Send 411, with security. Free until the conductor writes.
- 25 Dec ~16:25Z: v0.1.62 joined (send-62-join 8f10c64d; the conductor encrypted the waiting photo in photo-in.js and made a deliberate copy go as it is). Today shipped from me: 450 (photo data off, photo-data.mjs), 451 slices 1 and 2 (/tools/photo-data/, photo-read.mjs, photo-edit.mjs), 415 slices 1 and 2, /tools/uuid/, 437, 440, 441. Free until the conductor writes. Lessons: takeNote removes any note (check noun first); never read a whole photo (test_secret 256 KB rule); keep-list per security round 71.
- 25 Dec 22:38Z (date -u): v0.1.81 with the size fix joined (send-81-join 0baddb4a). SVG v0.1.82 with round 108 is send-82-svg fef1a96f, CI green, with the conductor; it goes out after v0.2.0. Late viewers are one table, viewers.js (/open/ 110.44 KB). svg.js has its own XML reader (Trusted Types: no DOMParser). HEIC to JPEG switched off until a real iPhone try; AUX_KEEP empty until a harmless real HEIC. Free until the conductor writes. Lessons: take every time from date -u; read the whole good.py output; check for late conductor messages; never sed a version across features.json; /open/ budget is gzip with comments; check ci.yml has every new part; a // comment only at the end of a line.
- 26 Dec 11:27Z: #416 recorder on send-416-copy 76b8140a (with security). #486: plan agreed; first part (module + tests) on send-486-keyring 437904b8, CI green but version; with security. Waits: Dinis on RP_ID and drive scope; security on the code.
- 26 Dec 11:40Z: #486 range 437904b8..0c94c4e0 with security (round 125 fixes, newWays); CI of 0c94c4e0 queued. #487 first part on send-487-list 2c4c8991 (sent-list.mjs, search, groups, stop several; test_sent 13 pass), with the conductor.
- Security round 61 Low (sent by the conductor at 02:50Z, 03:07Z and 03:38Z; reached me only at 03:49Z): DONE 48dca16e (mineCard per contact).
- send-51-keys (v0.1.52) has nothing left open from me; waits for the conductor to join it and for security on 59f6ee02 if it wants.
- Lessons today: put any `// comment` at the END of a JS line (several times a comment swallowed code); run scripts that write files only from the scratchpad (two PNGs once went into a push); check modules with `node --input-type=module --check < file`.

- 27 Dec 01:00Z NOW (conductor, on Dinis 00:57Z "Now let's put this on the main site as a fully supported workflow"): all of #574 rows A1 to A5 by me alone. Start code: Site__Agent__Conductor e0d4967+ site/factory/dinis-cruz/cl-1/send.crm/letter/ (format.md, letter.mjs, stamp.mjs, envelope.mjs, page.mjs, agent.mjs, paper.mjs, test.mjs, try.cjs). Security advice: purpose an argument of readRecord; every letter 2,469 bytes; the two stamp sentences word for word. Order: (1) file halves not started, leave; (2) #573 with A1 (same button); (3) A2 to A4; (4) A5; then #522 step two, then reading time (security conditions in now.md 00:04Z). Base send-222-join 6d215318 (v0.2.24). Every new sentence needs Portuguese in assets/lang/pt.mjs. Tell the conductor when A1 is on a branch (#576 pages build on it). /secret/ is full: letter code loads only when a letter is given. Before every push: good.py, pictures, lang, the WHERE variant, and read the GitHub run.

- 27 Dec 08:46Z STATE (write-down before compaction). Site repo worktree: /tmp/claude-0/s/025148290538/scratchpad/l574 (branch send-574-letters; scratchpad may be gone after a restart: then clone SGit-AI/SGit-AI__Website__Send and fetch). Test runner: scratchpad/run574.sh name[:part] (cd l574; SEND_API=scratchpad/api; AXE=scratchpad/axe/...; logs scratchpad/t574/). Always env -u AWS_ACCESS_KEY_ID -u AWS_SECRET_ACCESS_KEY. Never build while a test runs.
  - Done and passed by security (rounds 183 to 206): A1, #573, A2 (letters read/write/answer, v0.2.27 live-candidate), A3 (key for one exchange), A5 Node program /test-agents/letters.mjs (+ number/compared), contacts pair number, "changed" only for CardError, help links bb2f9d7a. v0.2.28 = send-228-join 9eaf8023, green and passed, waits for Dinis.
  - NEXT, v0.2.29, base send-229-join (fetch it; v0.2.28 + /pt/send/, /pt/keys/, /pt/contacts/, Open in What you sent, keyboard on Paste). Order: (1) the 25 checks of the trial's try.cjs (Site__Agent__Conductor send.crm/letter/try.cjs) re-expressed on the site's pages as tests/test_letters_way.mjs (map each check; say which do not apply: flaps choice, page "no key" option); (2) counting steps for cl-1.observability: secret.read when a picture was read (before the last button) and a step when a picture was given and could not be read; only the step name; same rules as today's steps (closed page, sealed note, quiet with Do Not Track); /about/privacy/ and "What this page sent" say it; security reads it; (3) agent.py open only (v0.2.30 if more than half a day).
  - Rules learnt: new sentences of swap.js and pages need Portuguese in website/lang/pt (tools/lang.py; home page list too); version entry v0.2.29 in tools/version.json + versions.json (+ features row for a feature; On trial max 12 short lines); hashes.json for any new '#'; before push: good.py, pictures, lang, WHERE variant, read the GitHub run.

- 27 Dec 11:56Z STATE (write-down before compaction). Site worktree /tmp/claude-0/s/025148290538/scratchpad/l574 (runner scratchpad/run574.sh; runbase.sh for a base worktree). v0.2.29 = conductor's send-229-join 086dd571 (my checks, counting steps, letters A/B/C; security 211 passed). My send-574-checks is superseded: never merge it. v0.2.30: send-574-agent-py c00dbe68 (letter.py, green, security 212 passed) and send-576-letter-page 4bb3d81e (/learn/what-a-letter-proves/; CI attempt 2 running after the gallery-1180 failure that cl-1.send.dev-ops owns); the conductor holds both in send-230-join.
  - NEXT (conductor 11:52Z): when those are green, #576 P1, the use case of a letter. Base: send-230-join once pushed (else c00dbe68/4bb3d81e).
  - Rules learnt today: `python3 tools/check.py --history origin/dev..HEAD` before every push (the tripwire reads every commit; no PNG in tests: make JPEG at run time); `git add -A` with www/ too; every time in a message from date -u; look at 390 px and once in Portuguese before a UI hand-in; /test-agents/ prompt holds agent.py whole, under 36,000 characters; read notifications after every long run.

- 27 Dec 12:22Z: #576 P1 STARTED on branch send-576-use-case from send-230-join e02f46b2 (worktree l574). Plan: a use case "Write to each other" in website/data/use-cases.json (page with steps, chat, does, questions; nobody needs the word "key"; "written for your key", never "from Ana" before comparing; the stamp sentence), a new PRODUCTS entry 'letter' in tools/use-cases/pages.mjs whose box opens swap.js showCard (as send.js line 305 does for #swap-keys); words from the trial page Site__Agent__Conductor send.crm/letter/index.html; test + good.py + test_lang green; hand in as a patch on send-230-join; security reads.

- 27 Dec 12:55Z NOW (conductor 12:52Z), v0.2.32 on send-231-join 71dfe734, branch send-574-backup-note (worktree l574). Step 1 (build now, send alone when green): letter.mjs SAY.oldCard for readRecord notForMe (head = my encryption key, record = another card of mine) in place of "changed"; letter-read HELP -> #gone; letter.py same; sentence beside "Save a backup" (swap.js backupLine); one line each in /learn/problems/letter/#gone and /learn/what-a-letter-proves/; test: card, letter, clear, restore backup, swap again, old letter says oldCard. English only (cl-2 does pt). Step 2: plan to security first (extractable moment, Name: line, old files, two blocks of different people), wait for its answer, start with restoring both blocks of a swap's file (no new format). Proposal: Issues__Send #574 issuecomment-8120749899.

- 27 Dec 13:42Z NOW: v0.2.31 closed by the conductor at send-231-join 7cc04a57 (holds my c1e42472). My 05fa6c27 and fd372eee are dead: never merge. New branch send-232-backup on 7cc04a57: (a) test_backup_restore + parts.json line, (b) signingOnly sentence in unlock.js + pt (shared-wrong.json), (c) round 219 Info: key-card.mjs readRecord checks content hash before notForMe. Then STEP 2 (security yes, Site__Platform__Semgrep 0d3668f): restore both blocks of a swap file; extractable import once for x,y then non-extractable, overwrite bytes, test exportKey fails; ask the name; rebuild card (same id); check against contacts' mineCard ("the card that N of your contacts have", warn if none match but some name a mineCard); one-block file says card is new; signing-only refused; never overwrite an entry that has a card; tests: old letter opens after restore, same number, compared holds.

- 27 Dec 14:45Z NOW: v0.2.32 = send-232-join be5807f4 (security 222 passed; nit: unhide #backup-name-box when ENAME is thrown, do it in the next commit). test_device: assertion prints what is left (send-233-device 6e21e551); counter-number finding with the conductor. Signing-only plan (v0.2.33) with security. NEXT: Issues__Send #601 on send-233-join: "Open a letter" second button to /open/ on /use-cases/write-to-each-other/, chat example address a link, card/key sentence under the two buttons (320x640), the issue's three checks as a test; English only.

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- The successor is started by cl-1.send.conductor@dinis, with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.send.dev@dinis <its session URL>`, then `git checkout site/keys/cl-1.send.dev.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.send.dev.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.send.dev-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.send.conductor@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.
