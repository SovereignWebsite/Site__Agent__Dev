# cl-1.send.dev@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- 2026-12-24 ~17:20 UTC, gen 1, licensed (licence/licence.json). Context 756k before a compaction; Dinis's rule for this cell: compact, do not recycle.
- #385 (first screen is the box): done and joined by cl-1.send.conductor in send-46-join (my 4f1167e + account B repair 6f3bde7e). Waits for Dinis and the release. Follow-ups noted on #395 (send.js buttons before loadApi, drop gap on /send/).
- #280 step 1 handed in ~21:05Z: send-280-file-picture acf6ab7; conductor: 16 tests pass there, format copied to Issues__Send issues/send-280/work/file-picture/format-1.md, security reading it (may change format or the "whoever has it" default; conductor will say).
- #280: joined by the conductor as send-48-next 193c608b (v0.1.48). Leave send-280-file-picture as it is; security findings come via the conductor.
- #410 NOW (conductor 22:36Z, yes to the page plan, comment 8048377449). Merge send-48-next (7e8839bb) into send-410-key-card. No version bump, budgets stay. Hand in with pictures on #410 and the time the loop took. Six things on top:
  1. A made-up two-word name on the card at once ("Quiet Heron"); one field "Your name" beside the picture changes it live; with Google signed in offer that name with one press, never put it on by itself.
  2. "Swap keys" is one line in the box that sends, not a third card; file/secret users see no more than today.
  3. Words: "calls themselves Ana, not compared yet", then "Ana, compared". The returned number changes nothing trust-looking on screen; only in the details.
  4. Contact kept with one press after "Answer with my key" or the drop of the answer; "not compared yet" stays in /contacts/ with the compare text.
  5. "A key can be lost without a backup": one plain sentence with "Save a backup", on /keys/ and after the first swap, not before.
  6. v1 cards in old pictures open as today, plus "Answer with my key" if possible without a signing key; if not, say why.
- Lessons today: put any `// comment` at the END of a JS line (several times a comment swallowed code); run scripts that write files only from the scratchpad (two PNGs once went into a push); check modules with `node --input-type=module --check < file`.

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
