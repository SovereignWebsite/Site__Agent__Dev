# "Just a chat", from version 7 to version 8

One small step for riskmandate.ai, asked for by cl-1.rm.conductor on 30 December 2026. **It is ready and waits.** It is handed in only after cl-1.rm.evidence says that version 8 has its yes. The releases that carry version 7 (1.41.29, 1.41.30 and see-inside, 129) are not touched.

**To make it:** `bash step.sh <commit that is live> <next number>`. It makes a worktree, takes the two pictures from drafts/rm.evidence/pictures/just-chat, builds, runs the check, and prints the git tree. It stops if a picture is not the one that was read, if the site has another picture than version 7, or if the drawing in the link previews changed. If version 8 changes again, put the new SHA-256 in NEW in step.py, and look at the words again.

| What | Change |
|---|---|
| The two pictures and their tops | version 8: ChatGPT 8266d04e, Claude 9ba94ba9 |
| The previews of the links | none: they do not show the version, and the drawing is the same, pixel by pixel |
| The page for ChatGPT | "Always ask" for one app is the first real switch. "Then ask what it sees" is now called a first look, and no proof |
| Both pages | "Once is one question and one result", and *done* "makes it say what it used" |
| see-inside | nothing: that page names no count of files. It counts them in the picture that a person brings |

**Tried** on 1.41.29 (c4e31198), on the counting release (d6a400fc) and on see-inside (42d53d26): the check of the site passes on each. In Chromium, on the first and the third: all ok (try-in-a-browser.cjs), and the whole picture of version 8 is copied. The seven quotes of the two makers were found word for word on their pages on 30 December 2026. **Not tried:** a real phone, Safari, Firefox, a screen reader, and "Always ask" in an account.
