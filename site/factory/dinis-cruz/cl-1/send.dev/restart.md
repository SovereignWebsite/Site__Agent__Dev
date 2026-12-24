# cl-1.send.dev@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- 2026-12-24 ~17:20 UTC, gen 1, licensed (licence/licence.json). Context 756k before a compaction; Dinis's rule for this cell: compact, do not recycle.
- #385 (first screen is the box): done and joined by cl-1.send.conductor in send-46-join (my 4f1167e + account B repair 6f3bde7e). Waits for Dinis and the release. Follow-ups noted on #395 (send.js buttons before loadApi, drop gap on /send/).
- NEXT: Issues__Send #280, a file inside a lossless PNG up to 20 MB, step 1 only: one module (make + read) with tests, no page. Read the conductor's newest comment on #280 first (measurements and order). Branch send-280-file-picture from SGit-AI__Website__Send dev (43e74359, v0.1.45 live since ~18:35Z with the first screen of #385); one commit; tell the conductor the number. Take it by #175 (Taking comment, plan, hourly updates). Do not touch the home box (#406 comes into it).
  Requirements: card on top, file in the pixels below, one PNG; existing encryption (person's public key or passphrase); name and kind inside the encrypted part; own PNG writer if it saves ~15%; read without canvas where possible (own chunk reader + DecompressionStream); hostile input: sizes checked before allocating, hard unpack limit, clear error for a changed picture, never half a file. Tests: 1, 5, 20 MB byte for byte; after clipboard; JPEG, smaller copy, cut file refused with the right sentence; wrong key.
  Added 17:40Z: the dots can draw: the top bit of R, G and B belongs to a drawing, the other seven carry the encrypted file (about 14% more dots; the conductor tried 5 MB). Put in the format how many bits per channel carry the file, so the drawing can change later. Logo chosen: Fold, "SGit Send" (#348, folder fold-kit). Read the conductor's newest comment on #280 before fixing the format.
  Updated 17:41Z: Dinis wants it to look designed, not noise: two bits of each colour draw (dithered), six carry the file (5 MB -> 7.4 MB); see waves.jpg and try-the-waves.cjs in Issues__Send issues/send-280/work. The format says how many bits draw (0, 1 or 2); the reader needs only that number, never the drawing; the drawing is a separate, exchangeable piece.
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
