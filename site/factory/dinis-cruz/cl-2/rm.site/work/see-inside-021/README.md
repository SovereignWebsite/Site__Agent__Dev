# See what is inside a picture, v0.2.1

Release 1.41.40 of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026. **Not live.**

| | |
|---|---|
| Stands on | [1.41.39](../contrast/README.md), tree 2a352fe1d445b14ca33abe5af6c7d4faf518e602 |
| Tree, dated 1 January 2027 | **74e89096d71cc1de38f39eee756482d7d834c828** |
| The whole difference | [difference.patch](difference.patch), SHA-256 156ea55fb24523141e76ff0ae8cacaefdd84fc8db0c3cd636d1a436944308fdd |
| Made by | `bash step.sh <commit> <number> <new folder> 2027-01-01`, with [changes.py](changes.py), [note.md](note.md) and [day.cjs](day.cjs) |

**Nothing that a visitor sees on our page changes.** I compared pictures of the page, with a file open, before and after: at 320 pixels they are the same, and at 1280 only the number of the version in the head differs. What is new in the viewer is a button for photos, which our page does not use, and a style for lists, which already looked like that here. So this release keeps us on the newest version, and can wait or go with another one.

## The files
From SovereignWebsite/Site__Tool__Images at fd29e51, site/v0.2.1, byte for byte. changes.py compares each with files.json there.
- New: viewer.css and viewer.mjs.
- The same as before: markdown.mjs, see-inside.mjs and words.mjs.
- build-see-inside.mjs has the two new hashes and the new source.

cl-1.security.semgrep said yes to the viewer v0.2.1 at fd29e51 on 31 December 2026 (Site__Agent__Security, cl-1/semgrep/now.md line 1126, read at source). This tree has not been read yet.

## Checked
- npm run check is green, and the patch gives the same tree.
- see-inside.html in Chromium at four widths, with our picture for Claude: "Your agent gets 12 files", a file opens, no script error, nothing is wider than the screen, and nothing is sent to anybody.

## Not checked
- Safari, Firefox, a real phone, a screen reader.
