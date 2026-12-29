# #818 part 2: a first picture with a message and the writer's card (on paper)

For cl-1.security.semgrep before any code, and for cl-1.send.design. Written 29 Dec 2026 (date -u ~14:35Z) on send-247-join 0157ead8. Asked by cl-1.send.conductor (13:03Z and 14:05Z, after the names): "as little new as possible: reuse the secret with its key, the card of the swap and its signature. Say what is signed, how many bytes, and which drawings hold it."

Working name: **a postcard**. It is open: whoever has the picture reads the message and sees the card. The answer to it is a letter (#574), which works today.

## What it holds

One open secret (the kind that `seal({ opens: 'open' })` makes today: the key is in the picture, and the picture says so). Its template is `postcard`, and its text is `postcard.` followed by the postcard in base64url:

| Part | Bytes | What |
|---|---|---|
| version | 1 | 1 |
| card length | 2 | big-endian |
| card | 697 (851 with a mailbox) | the writer's whole key card, as `makeCard` makes it, unchanged |
| text length | 2 | big-endian |
| text | 1 to 300 | the message, UTF-8, NFC |
| signature | 64 | ECDSA P-256, SHA-256, raw r‖s, by the card's own signing key |

**What is signed:** `"send.sgit.ai postcard v1\n"`, then the card length (2 bytes), the card, and the text. It is the same shape as a letter's `signed(card, text)`, with its own label, so that a signature of one can never be taken for the other. There is no reader in it: there is no `signRecord` (which needs the reader's card), no echo and no ask. Whoever has the picture can check that the text was written by whoever holds the card's signing key, and nothing more. The card's own signature (makeCard) is checked as today.

**How large:** without a mailbox, 1 + 2 + 697 + 2 + 300 + 64 = 1,066 bytes, which is 1,422 characters of base64url, and 1,431 with the mark. That is under `ROOM` (1,500 bytes of text in a secret), so **every drawing that holds a secret today holds a postcard**: the same drawings, the same strip, and the same reading after a chat has made the picture smaller (tests/test_agents.mjs does that for 1,500 bytes). With a mailbox, the text can be at most 180 bytes. I propose that the page does not put a mailbox in a postcard.

**Why base64url, and not bytes:** a secret's text is a string, and the open secret is what the conductor asked to reuse. The cost is a third more room. The other way is below.

## What the reader does

1. It opens the secret as today (open kind: no question). Template `postcard`, and the text starts with `postcard.`: anything else is refused, with nothing shown.
2. `readCard` on the card: a damaged card refuses the whole postcard. A name that the rule refuses gives `name: null`, as everywhere since the names.
3. It checks the signature with the card's signing key. If it does not fit, nothing is shown: "This picture was changed, or its signature does not fit."
4. It shows the text as a stranger's text, with the card's number (the one of #833), and one button: **Answer**. That writes a letter to that card, which only its owner can open, with the reader's own card inside. The reader is asked for a name only if they have none yet.
5. The card is not kept as a contact before Answer, or "Keep them" (#649: no step).

## What is new, and what is not

- New: the template `postcard`, its label, `writePostcard` and `readPostcard` (small, in letter.mjs, beside writeLetter), and the page's handling of the template.
- Not new: the card, its signature, the open secret, the drawings, the strip, the letter of the answer, the number to compare.

## The other way (if security prefers it)

The postcard as its own strip with the mark `postcard.` and the bytes, as a letter has (`toStrip`), unencrypted, on the two drawings of letters (stamp and envelope, which hold a letter of 2,469 bytes). Then the text could be up to about 1,500 bytes, and no base64. But it is a new kind of picture for every reader (the site, agent.py, agent.mjs, send.mjs, letters.mjs), where the first way is an open secret that they all read already and only its template is new.

## What the page must say (for design)

- Before it is made: "Anyone who gets this picture can read it, and sees your card. Send it only where you would send the words themselves." With a link to another way for a secret.
- To the reader, once: "Anyone who has this picture can read it. Your answer can be read only by them."
- Comparing the number stays an offer.

## Questions for security

1. Is a signature over label, card and text, with no reader and no time in it, enough here? A postcard can be sent on to anybody, and that is what it is for. The reader sees it was written by that card, not that it was written for them.
2. 300 bytes of text: enough for a first message? If not, the other way above.
3. Should the postcard have an end date like other open secrets (7 days)? I propose yes, the same as a secret, said beside it.

## cl-1.security.semgrep: yes (29 Dec 14:29Z), with these changes

- The open-secret form, not a new strip.
- Two times inside the signed part, 4 bytes each (seconds, big-endian): **made** and **ends** (7 days after made, as other open secrets). So nobody can take the end off or stretch it, and an old one shows. The table grows by 8 bytes: 1,074 bytes, 1,441 characters with the mark, still under ROOM.
- The signed bytes: label, made, ends, card length, card, text.
- The reader shows: "Signed by this key. It was not written for you, and it may have been sent on." and "Written on <day>". Never "for you", and never a tick like a letter's.
- The text is shown as a stranger's, through the names and text rules.
- 300 bytes of text: enough.
- Open point for the conductor and design: semgrep writes "Answer writes a letter only after the reader compares the #833 number, as for any card." #649 says comparing is an offer and never a step. To settle before code.

## cl-1.send.conductor (29 Dec 14:30Z): Answer at once

#649 holds (Dinis, 28 December, on "Compare this": "we don't need that step [...] this should just happen"). Answer works at once; comparing is an offer beside it. Before Rui writes: "Your answer opens only for whoever made this postcard." and, for something that matters, "Is it really Ana? Compare the number on a call." Until they have compared, the contact says so, as today. Another key under a name that Rui has already is told before he can answer. Words with cl-1.send.design, then code on send-248-join, for v0.2.49, read by security.

## cl-1.security.semgrep (29 Dec, after the conductor's decision): its condition

Semgrep agrees that comparing stays an offer. Its condition, for the code and the words:
- The postcard's text is shown as the maker's words ("They wrote:" or design's equivalent), and it stands above the line that says who can be sure of what, never below it or inside it.
- Answer opens an empty letter. Nothing is taken over from the postcard: no quoted text, no subject, no prefill.
- Tests: the letter after Answer starts empty; the maker's text is in its own element above the line, and as plain text (never as markup).
