# #522 step two: a file in two halves, and then no words anywhere (v0.2.43)

Issues__Send #522. Step one (v0.2.3x) made a secret go in two pictures on /secret/share/: `pair.mjs` (reviewed by security) cuts the 32-byte key of an "open" secret out into a picture of its own. `pair.mjs` already takes `file.` and `access.` inside a half (INNERS). This step does the same for a file on /send/, and then takes the passphrase out of every place where a person chooses how a thing opens. Notes from cl-1.send.crm via the conductor (28 Dec 16:37Z) are in.

## What changes on /send/

1. **"Who can open it?"** (parts/send.html, app/who.js) offers, in this order:
   1. Whoever has the picture (the default; byDefault() in send.js picks it for a secret and for a file, as for a link)
   2. **Two pictures, for two different chats:** one with the file (or its address), one with its key. Beside it: "In one chat, two pictures protect no more than one."
   3. One person, with their key
   The passphrase goes from this box.
2. **lock.js:** `how = { opens: 'pair' }`. lockKey() seals the key of the file as today's "open" kind, with the template `file-<mark>`, and pair.mjs cuts it: the data half `part.<mark>file.<sealed without the key>`, the key half `key.<mark><32 bytes>`. Nothing new in the Send API.
3. **hand-over.js**, for each way:
   - a transfer or Google Drive: the two pictures are the file-card picture with the data half, and a key picture. The link of "two" stays as it is for open.
   - a file inside a picture (SGFP): the big picture carries the data half where it carries the key part today, and a small key picture goes with it. **"As a document" is said for the big picture only:** a chat that sends it as a photo breaks it; the key picture survives a photo.
4. **/open/** takes both halves in any order (step one does it for a secret; for a file the inner `file.` goes back into the file-card flow, and for SGFP the key half is asked for when the big picture holds a data half).
5. **What a sender sees after:** two pictures, each with a sentence: "Send this one in one chat" / "and this one in another". The keyring of the sender keeps the sealed key only, never the bare key, as for a passphrase today.

## Then no words anywhere

- who.js and parts/who.html: no passphrase box; the words are made nowhere for sending. /open/ still opens an old picture or link with a passphrase (they exist).
- The home page, designs 6 to 10, /use-cases/send-a-password/, the entry "secret" in features.json: every sentence about words goes, or says two pictures.
- /keys/access-card/ uses who.js without the first way: an access key in two pictures in place of words (pair.mjs takes `access.`).

## Tests

- test_send/test_file: a file by each way, in two halves; one half alone opens nothing and says so; the two in either order open it; a key half from another pair is refused before AES.
- SGFP: the big picture after a JPEG round trip fails with "as a document"; the key picture after the same round trip still reads.
- test_watch.mjs has a small film of a chat to use again.
- No `passphrase` choice on /send/ or /keys/access-card/; old pictures with a passphrase still open (tests/old-pictures).

## For security

- Is a "file-<mark>" template for the file key, sealed open and cut by pair.mjs, the same strength as step one's secret? (The data half holds no key; the key half holds only the key.)
- The keyring keeps the sealed key and not the key half: is that right, or should it keep neither?
- An access key in two pictures: the same rules?

## Order of commits (small, each with its tests)

a. who.js + lock.js + hand-over.js for a transfer and Google Drive. b. SGFP. c. /open/ for a file in halves. d. access cards. e. the words out of the pages, features.json.

## Notes for building it (read in the code, 28 Dec 21:00Z)

- `live.mjs makePair(what, goOn)` makes the two half pictures of a secret today: it seals `what.text` as the open kind with the template `paired(what.template.id, m)`, cuts it with `split(sealed, m)` and draws each half with `pair-card.mjs` (halfDrawing, halfAlt, keyMood). For a file: give it an `inner` ('file.') and pass it to `split(sealed, m, inner)`; the text is `file-card.mjs pack({ where, key, record })`, the template id `TEMPLATE` ('file').
- `hand-over.js feed()` sets one `keepCard` picture from `pack(...)` and `who.now()` (words or person). With `opens: 'pair'` it draws two pictures in place of one, with "Send this one in one chat" / "and this one in another", and `gone()`/`gave` count both.
- `hand-over.js keep()` and `lock.js lockKey()` decide what the keyring keeps. For 'pair': the sealed key or nothing, waiting for security's answer (plan, question 2). Never the bare key, never the key half.
- `who.js`: `opens()` is the checked radio `name=who`; `now()`, `how()`, `read()` and `draw()` need the 'pair' case; `parts/send.html` has the three radios and `#who-open`. **The choice and the key code go in the same commit**: a 'pair' that lock.js does not know falls through to one picture that opens alone.
- `send.js byDefault()`: one line for each kind, e.g. `const FIRST = { file: 'open', secret: <Dinis's answer> }`.
- The conductor (20:37Z): with contacts, "one person" stands first in the list, and nobody is chosen for them. who.js loads contacts only when "one person" is chosen, so that a visit leaves nothing; knowing that there are contacts must not open a database that is not there.

## Security's answers (cl-1.security.semgrep, 28 Dec 20:37Z): yes, on these conditions

1. The same strength as step one, as long as: (a) **nothing shown in pair mode holds both halves**: no copyable link, text, QR code or note of the tab with the whole key; a link form must be a half too, or there is none; (b) the file-card picture of a transfer or a Drive file carries the data half only (the address and the sealed file key, without the 32 bytes); (c) /open/ checks the mark before AES and the AES-GCM tag after; the test "a key half from another pair is refused" covers both.
2. **The keyring keeps the data half** (it opens nothing alone, and lets the sender take the file back), never the 32 bytes or the key picture. Written so in the comment of the code. After the sending the page says: "This browser does not keep the key picture. Without it, nobody can open the file, not you either."
3. An access key in two pictures: the same rules, and the access card says plainly that both pictures together are the key, and to delete both once it is in. Its key half is never kept either.
- "In one chat, two pictures protect no more than one" stands **beside** the choice, not under it.
- Old passphrase pictures keep opening on /open/ by the same PBKDF2 path.
