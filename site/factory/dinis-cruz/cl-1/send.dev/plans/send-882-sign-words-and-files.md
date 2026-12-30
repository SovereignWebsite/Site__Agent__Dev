# #882: words and files signed as one (not started)

Security (cl-1.security.semgrep, 30 Dec 2026, 10:05 UTC) said yes to signing words and files as one zip, as a file for one person is signed, on four conditions:

1. The signed statement covers the hash of the whole plaintext zip and the fingerprint of the person it is sealed for, so that it cannot be sealed again to somebody else and read as sent to them.
2. The reader shows the words and the files under one banner, from one check. If the signature fails, nothing of it is shown, as for a file today.
3. Wording: "Signed by {name in your contacts}" only when the signing key is one of the reader's contacts; otherwise "Signed by a key that is not in your contacts" with its short fingerprint; never the sender's claimed name as if checked. Unsigned stays "Not signed: anybody who has your key card could have made this."
4. Only when it is signed does the line "With a file, they cannot see that it is from you. Tell them in the chat." go.

Send the built head to security. Its turn comes from the conductor (after v0.2.61, words and files).

## The plan (30 Dec 2026, for security before any code), on v0.2.61 (send-dev-844c 224e2ad0a)

Scope: what goes inside one picture for one person who is a contact with a key card: the words-and-files zip (#844), and by the same code a single file in a picture for that person. A link (a transfer, Google Drive) is signed already (hand-over.js, fileRecord) and does not change.

1. The record. signed.js gets `plainRecord(send, fingerprint, { bytes, name })`: key-card.mjs signRecord with purpose 'file', content = the plaintext bytes (the whole zip as made, before lockFile), name = its name, to = their card (to.id is in the signed body, so the record is for that card alone: readRecord refuses 'notForMe' for anybody else, also if the person seals the same key again for a third). from = my card of the swap with them (mineFor, as today: several keys or the key gone, then it goes unsigned and the page says so, never a guess).

2. Where it travels: inside the seal, never beside it. Today the picture's key part is the file key sealed for the person ("s.…", sealKey). With a record, the key part becomes a sealed secret for the person (lockSecret, the same seal) whose text is file-card.mjs pack(), template 'file', version 2: the lines "2", where, key, record. `where` is a new plain token "in." (the file is in this picture), which unpack() takes only for a picture of a file; an older page says "made by a newer page" (EFILENEW). Without a record nothing changes: the key part stays the sealed key. Size: a record is under 400 bytes; the key part limit is 4,096.

3. The reader (/open/, picture-file-look.js): a key part that is a sealed secret of template 'file' with where "in." is opened by unlockSecret (the person's key, as today), unpacked, and handed to openFile as the key and the record. openFile decrypts, then checks the record against the plaintext it got (checkFile with the plaintext bytes in place of the stored bytes, the same verify(): signature, from, content hash, for me, name). 'bad': nothing of the file or the words is shown, and the page says something was changed, as for a signed link today. Otherwise one banner above the words and the files (#zip-words and the list), from that one check.

4. Words of the banner, per your condition 3. Today's fromLine says "From Ana, compared." / "From somebody who calls themselves Ana, not compared yet." / "Signed by a key that is not in your contacts. If you know who it is, swap keys with them again." The name is always the contact's, never the card's. Question: keep fromLine as it is (the secrets and signed links say it so), and add the short fingerprint to the 'unknown' line; or change all three to "Signed by Ana" / "Signed by a key that is not in your contacts (ab12 cd34)"? I would keep one wording for secrets, links and pictures. Unsigned stays "Not signed: anybody who has your key card could have made this."

5. The sender's line (c), "With a file, they cannot see that it is from you. Tell them in the chat.", stands until signerFor() gives a signer for the chosen person; then it goes. If the signer is lost before the picture is made (EUNSIGNED), the picture is made unsigned and the line comes back with the reason, before Make the picture.

Tests: signed words and files open with the banner for the contact; a stranger's card cannot open it; the same key sealed again for a third person is refused (notForMe); one changed byte in the zip is refused and nothing is shown; an unknown signer gets the unknown line; without a card it stays unsigned with the line (c).
