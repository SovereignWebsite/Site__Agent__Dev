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
