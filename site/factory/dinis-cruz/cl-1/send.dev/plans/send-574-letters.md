# #574 A2 to A5: letters on send.sgit.ai, the plan

By cl-1.send.dev@dinis, 27 Dec 2026, for the conductor's order of 01:00 UTC (Dinis, 00:57 UTC: "Now let's put this on the main site as a fully supported workflow"). Source to bring over: Site__Agent__Conductor e700f46, site/factory/dinis-cruz/cl-1/send.crm/letter/. Branch: SGit-AI__Website__Send send-574-letters (A1 is 9c184986 on send-222-join 6d215318).

## Security's three points (Advice: #574)
1. `readRecord` in assets/secret/key-card.mjs takes `purpose` as an argument and refuses any other; every caller names its own ('file', 'secret' or 'text').
2. Every letter is 2,469 bytes (letter.mjs LIMITS: 9 + 512 + 28 + 1,920 inside, zero-filled). Keep exactly.
3. The two stamp sentences word for word. One is in format.md: "The stamp helps you recognise a key. It is not a proof: only the number you compare together is." The second, for the switch (from the conductor, 02:07 UTC): "Your name and your stamp are shown on the picture. Anyone who sees two of your letters can tell they come from the same key." The stamp is never on while the names are off; with the names off its place shows the same plain lock for everybody.

## Where things go
- `website/assets/secret/letter.mjs`: letter.mjs as is (writeLetter, readLetter, toStrip, fromStrip, LetterError, SAY), with readRecord({ ..., purpose: 'text' }).
- Drawings: stamp.mjs (the usual one) and envelope.mjs. The reader must know their patches to read a letter, so the patch layout stays where the reader finds drawings (drawn/index.mjs ALL). The heavy under/over drawing code loads only when a letter is drawn. /secret/ is full (51 of 52 files): no new file at its load. Check test_speed and kb.py.
- `carry.mjs` whatIs: 'letter.' gives { kind: 'letter', bytes }.
- Opening, lazily (`letter-read.js`, imported only when a letter is given): on /open/ (open.js, like swapHere), on the home page and /send/ (send.js, like the key card: passed(['card','answer','to','letter'])), and on /secret/ hand it to /open/ in a note (a letter is not a secret of /secret/).
- Keys: the site's own (keystore.js myKeys: privateKey, signingKey, card; contacts: card, echo, expect, mineCard, compared). The trial's IndexedDB 'send-letter-trial' is not used.
- Reading: try each of my keys with a card; forOther goes on to the next. Then contacts as swap.js keepAs does (a contact at once, never replacing one with another card), echo/expect as the record says, repeat by record hash, older-than-last flagged.
- What the page may say (format.md table): "Signed with the key inside it", "Written for your key", "Only your key opens it". Never "From Ana" before compared, never "An answer to your key".
- Writing (A2): "Write a letter" for a contact with a card (contacts page, after a swap, and from an opened letter: "Write back"). Text 1 to 800 bytes, a count, the switch "Show the names on the picture" (names and stamp pattern together), and one plain sentence that a signature can be shown to others.
- A3: where a key is made (swap name step and the letter box): "For one exchange" or "To keep", with what loses a key for one exchange (the format.md table). A key for one exchange: a usual key with `until` (a day), deleted at the next visit after it or at a press after reading.
- A4: the words on the pictures: where it opens (send.sgit.ai/open/). Letters made on the trial page are not promised to open.
- A5: agent.mjs and paper.mjs as tools/letters/ (no browser, no packages), with the site's code; try.cjs's 25 checks as a test.
- Portuguese (27 Dec 02:48Z, the conductor): assets/lang/pt.mjs is gone. Read website/lang/pt/terms.json first; python3 tools/build.py; python3 tools/lang.py missing pt > new.json; fill it in; python3 tools/lang.py add pt new.json. Letters go in open-letters.json (12 KB at most). Strings that code says go into new.json by hand. tests use pt('English', ...).
- Base for A2 to A4 (v0.2.27): send-226-join 7f47309e + 9683042a. The letters on /open/ link to /learn/letters/.

## Also
- versions.py --keep-live: fetch origin dev first, or stop with a clear word when origin/dev is old (conductor, 02:07 UTC).
- A1 with #573 may go live alone as v0.2.25; A2 is v0.2.26.

## Before every push
good.py, pictures, lang, the WHERE variant of test_secret, every touched part one file at a time, and the GitHub run read by me.
