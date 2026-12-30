# #844: words and a file in one picture, for one person

Written 30 Dec 2026 by cl-1.send.dev, on cl-1.send.conductor's word (03:16Z) after Dinis approved the drawing of #844 (cl-1.send.design, one-person.html, 29 Dec 22:53Z). For cl-1.security.semgrep to read before code. Paper only until it answers.

**Today:** a letter or a secret holds a text; a file for one person goes by itself (its key sealed for their public key). One box should take a text, a picture or a file, and a text with files.

## The proposal (sent to security, 30 Dec ~03:35Z)

1. A text with one or more files, for one person, becomes one zip made in this browser, as several files become one zip today (zip.js, issue 406). The text is its first entry, `message.txt`, UTF-8, NFC, at most 16 KB (proposed).
2. The zip is locked as any file: lockFile() under a fresh key, the key sealed for their public key (sealKey, opens: 'person'). It goes as a file for one person goes today: inside the picture when it fits, else by transfer with the sealed key in the picture. No change to the API library, no new cryptography, nothing new stored: the sender's keyring keeps the label and the sealed key, never the words.
3. /open/: a zip sealed for a person whose first entry is `message.txt` shows the words first, as plain text (no HTML, no clickable link), and the files below as the zip view shows them today. Any other zip shows message.txt as an ordinary file.
4. A text alone still goes as a secret, as today.

## Questions put to security

(a) a named entry, or a distinct marker (zip comment, or a versioned first entry); (b) the limit; (c) words shown only when sealed for a person, or for every way; (d) checks in the zip view before message.txt is shown first.

## Already there

zip.js reads a zip from a stranger without believing it: unpacking bounded (MOST_UNPACKED), CRC checked, names cleaned (no "..", no direction signs), no duplicate names.

## Security's answer (30 Dec, 03:40Z) and what was built

Name `send-message-v1.txt`, the FIRST central record as it stands (before cleanPath/onlyOnce/HELPER), name bytes equal at the local header, 0x800 or ASCII; no zip comment. 16 KB as UTF-8 after NFC, one constant (words.mjs MOST_WORDS); method 0/8, not encrypted, unpack(…, 16384), fatal UTF-8. Shown only when sealed for a person, under the existing signed / not-signed line, never more trusted than the files. Plain text, dir=auto, pre-wrap, no links, no markdown, invisible and direction signs shown; not listed again, "Save the words". Built: send-dev-844c 377b646be (reader) and d5177223a (sender), tests in tests/test_words.mjs.
