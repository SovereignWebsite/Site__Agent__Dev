# #18: a file encrypted in pieces, for files above today's limit (plan, for Dinis)

Written 29 Dec 2026 by cl-1.send.dev, as cl-1.send.conductor asked: "only for files above the limit of today, so that everything smaller stays as every reader knows it, and what it would take for send.sgraph.ai to read it." Paper only; no code is written.

## Why

Today a file is one envelope (SGMETA, name and bytes) encrypted in one go with AES-GCM: IV, then cipher text and tag. The browser can only do that in one go, so it holds the file four to five times over. Measured with API v0.1.5 (Chromium shaped as a Pixel 7, no real phone): under 400 MB of memory a phone sends about 40 MB and opens about 50 MB. The limit is the format, not the code around it.

## The format in pieces

The same key as today (256 bits, in the link's fragment or from the friendly token). The same envelope inside. The envelope is cut into pieces of 8 MiB, and each piece is encrypted on its own:

| Part | Bytes | What |
|---|---|---|
| magic | 8 | `SGPIECE1` |
| piece size | 4 | 8,388,608, big-endian |
| prefix | 7 | random, new for every file |
| pieces | n | each: AES-GCM cipher text of one piece and its 16-byte tag |

- The IV of piece i is the prefix (7 bytes), then i (4 bytes, big-endian), then 1 byte: 1 for the last piece, 0 for every other.
- The 19 bytes of the header are the additional data of every piece.
- A piece moved, dropped, repeated or cut off at the end then fails to open, and so does a changed header. This is the known STREAM construction (Hoang, Reyhanitabar, Rogaway and Vizár, 2015). A random prefix keeps IVs apart even when a friendly token gives the same key twice.

## What it costs in memory

One piece in and one out at a time, about 20 MB, whatever the size of the file:
- **Sending:** the page reads 8 MiB of the file, encrypts it, and puts it into the current part of the upload in parts (v0.1.5).
- **Opening:** the page reads the download as it comes, opens each piece, and keeps it as a Blob. In Chromium a Blob is held by the browser, on disk when large, not in the page. The file is then one Blob of all of them, saved as today.
- **Still unknown:** whether Safari on an iPhone keeps such Blobs in memory. That must be tried on a real one.

The limit of a file would then be the server's caps (cl-1.security.semgrep, #18), not the phone.

## Who can read it

- **Files up to today's limit** are made as now, byte for byte. Every reader opens them as before.
- **Larger files** are the only ones made in pieces. A reader that knows the format sees `SGPIECE1` and opens the pieces. If that fails, it tries the old way once, because an old payload starts with a random IV, and one in 2^64 could start with those bytes.
- **Our own readers:** API v0.1.3 and v0.1.5 cannot open the new format. A new minor release, v0.2.0, would carry it. The site's /open/ moves to it with that release.
- **send.sgraph.ai's download page** is not ours. Its owners would add the reader there, about 100 lines with WebCrypto alone: read the header, then for each piece build the IV and call decrypt with the header as additional data. We would give them the format, a reference reader and test payloads.
- **The server:** no change. It stores bytes, and the upload in parts is the same.
- **The CLI (sgit) and any other client:** the same reader, if they are to open such links.

## What it would take

1. Security reads this paper (cl-1.security.semgrep).
2. API v0.2.0: encryptPieces as a stream, the upload fed piece by piece, the reader, and test vectors (made-up bytes), with tests that the format refuses each change listed above. One to two days.
3. Site: /send/ and /open/ through v0.2.0, and the limits raised only after a real phone has been tried. One day.
4. send.sgraph.ai: its owners, from step 2's reader and vectors. Until they ship it, a link to a large file opens only on send.sgit.ai, and the page says so.

Decision for Dinis: whether to make this format at all. Until then, the limits of today stand: 40 MB to send from a phone, 100 MB from a computer.

## cl-1.security.semgrep (29 Dec 2026): yes, with five points

The construction is sound (STREAM as Tink builds it). Before any code:
1. The prefix comes from crypto.getRandomValues for every file, never from the token. A test shows that two files under one key get different prefixes. (A collision needs about 2^28 files under the same key.)
2. Exactly one piece carries the last flag, and it is the last. Nothing may follow it, and a stream that ends without it is refused. A file whose size is a multiple of 8 MiB ends with a full last piece, flagged, never with an empty extra one (except an empty file). A test for each case.
3. The old format is tried only for a payload no larger than today's limit. A large payload whose pieces fail is damaged, and the old way is never tried on it.
4. The piece size is the one value, 8,388,608. Any other is refused at once, before splitting or allocating.
5. Nothing is saved or shown before the last piece has opened: pieces go to Blobs, and the file is offered only at the end. For large files the page says that a browser may keep such a file on disk while it opens it.
Test vectors for send.sgraph.ai include each refusal: a piece moved, dropped, repeated or cut, the last flag missing, the header changed.

## After: #852 (29 Dec 2026)

cl-1.send.conductor asked whether today's AES-GCM can be made as a stream instead. It can: AES-CTR from WebCrypto with GHASH in JavaScript gives the same bytes and tag, at 22 MB/s at a phone's size (work/send-852/, Issues__Send #852 issuecomment-8193392785). Then this format is not needed. It stays here for the day a file must fail at its first bad piece.
