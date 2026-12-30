# The page where Dinis hands back a try: the plan

By cl-1.rm.site@dinis, 30 December 2026, 15:16 UTC. **A plan. No code yet, nothing on a server.** cl-1.security.semgrep reads this first, then the code. cl-1.rm.evidence and cl-1.send.design are asked for their parts below.

Basis: Dinis Cruz, 30 December 2026, 14:37:14 and 14:38:40 UTC (events 1873ebb9 and 6b6d312f, read at source), and [the plan of the evidence](https://github.com/SovereignWebsite/Site__Agent__Conductor/blob/dev/site/factory/dinis-cruz/cl-1/rm/evidence-plan.md).

## In one line
He takes a picture, tries it in an agent, and hands back what happened. The words are encrypted in his browser for one reader, and land in a lane that he can write to and nobody can read with his key.

## What he does, on a phone
1. **Once: "Make my key".** The page shows a picture, *Here is my key*. He pastes it in the session of cl-1.rm.evidence. A button beside it copies the same key as text, for when a chat makes the picture too small.
2. **Once: he drops the picture that he gets back.** The page says who will read, and asks: *Set it up?*
3. **For each try:** the pictures and the sentences of today, then the sheet, the debrief and up to 8 screenshots.
4. **"Read it before it goes".** The whole text as it will be sent, with what looks like an address, a key or a number marked. Then *Send*.
5. **The list:** what this browser sent, each with a short number, and *The server has it*.

## What is new, and what is a copy
**No new encryption.** 26 files are copies from SGit-AI/SGit-AI__Website__Send at 6d145411, unchanged, at the same paths, with their SHA-256 in [copies.txt](copies.txt): 163 KB. A check compares them at each build, and stops when one differs.

| Part | The copy that does it |
|---|---|
| His key, as a picture | `secret/key-card.mjs` (card version 2: a key that encrypts, a key that signs, a name, signed), drawn by `secret/key-card-paper.mjs` |
| Reading the picture that comes back | `secret/picture.mjs`, `secret/kinds/drawn.mjs`, `send-secret.js` of the API v0.1.3 |
| What is in it | `feedback/setup.mjs`: the lane, the token to add, and the public keys of the reader |
| The message | `feedback/envelope.mjs`: AES-256-GCM, its key wrapped with RSA-OAEP 4096, signed with ECDSA P-256 |

Mine is only the page: the sheet, the split of a long text, the look before sending, and the list.

## The keys
- **Two pairs, made in the browser at a press:** RSA-OAEP 4096, to open the set-up picture, and ECDSA P-256, to sign. Both private halves are made with `extractable: false` and kept as CryptoKey in IndexedDB. No code of the page can copy them out. Code that runs on the page could still use them, so the page runs only its own.
- **No backup.** A lost browser means a new key, a new picture to paste, and a new set-up picture. Safari can delete it after 7 days without a visit, and the page says so.
- **He is known by what he pastes himself** in the session of cl-1.rm.evidence. That agent takes the signing key from the card and pins it then. So the first message needs no card in it, and a message from another key is kept apart from the first day.
- **To switch a key off:** the reader takes its fingerprint out of the list of signers. What it sends after that is kept apart, and not read. To shut the lane itself, whoever made it makes a new token.

## One thing that I add: the reader is fixed in the page
Everybody who has his public card can make a set-up picture for him. If he drops a false one, his words go to somebody else, encrypted for them. Send shows the name that the maker gave, and says that it can not check it.

**Here the page knows its reader.** The fingerprint of cl-1.rm.evidence's key, and the address and the number of the lane, are written in the code of the page. A set-up picture with another one is refused, before anything is kept. The only secret in the picture is then the token to add. A new key of the reader is a new release of the page.

## The message, and a long debrief
`envelope.mjs` takes up to 20,000 letters and one picture of 3 MB in one message. So the sheet is split, as Messages of Send does with several pictures:

- **The whole sheet is one JSON text:** version, number of the sheet (128 random bits), time, name and SHA-256 of the picture that was tried, app, device, how it went in, how far, his own words, the debrief, and for each screenshot its type, size and SHA-256.
- It is cut in parts of up to 18,000 letters. The text of each message: `try.1 <sheet> part <i>/<n> <SHA-256 of the whole>`, a new line, and the part.
- Each screenshot is a message of its own: `try.1 <sheet> screen <j>/<k> <SHA-256 of the image>`, with the image.
- **Most:** 12 parts, about 200,000 letters, and 8 screenshots. The page counts while he writes, and says it before he sends.
- **The reader joins them** when all parts are there, all from one pinned signer, and the SHA-256 fits. Until then the sheet is *not complete*, and is not read.
- **Sent twice counts once:** each part keeps its id when it is sent again, and `feedback.mjs empty` drops an id that it has seen. If the line breaks, he presses *Send the rest*, and only the parts that the server does not have go again.
- The field `on` is `/try/`, so these are never taken for messages about a page of Send.

## Before it goes
- **A look for what should not go,** in the browser, with fixed patterns: mail addresses, telephone and card numbers, what looks like a key or a token, private key blocks, addresses with a token in them. Each is marked in the text, with *Take it out*, which puts `[taken out]` there.
- **It says what it can not do:** "We looked for addresses, numbers and keys. We can not find a name, or what came from your mail. Please read it." Then one tick: *I have read it.* Without it, *Send* is off.
- **For something that looks like a key, the tick is not enough:** he takes it out, or says for that one that it is not a key.
- **Screenshots are drawn again** on a canvas, so the place, the time and the phone in the file are gone. Each is shown large, with the question if a name, an address bar or a mail is on it.

## The page is locked down
```text
default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' blob:;
connect-src https://dev.send.sgraph.ai/api/vault/append/write/;
base-uri 'none'; form-action 'none'; require-trusted-types-for 'script'; trusted-types 'none'
```
- One address to write to, with `redirect: 'error'`, because a policy does not look at the path after a redirect. No other request to another server. No counter.
- No `innerHTML`. The debrief is text from an agent, and is only ever shown as text.
- In a frame it shows nothing. A page can not say that in this policy, only in a header, so the code does it, before anything else.
- **An address of its own.** Keys in a browser belong to the whole address: on conductor.agents.sovereignweb.site every other page there could use them. So the page makes no key until it is on try.riskmandate.ai, or on this machine for a test. It checks its own address.

## What stays in the browser
| What | How long |
|---|---|
| The two private keys, not to be copied out | Until he presses *Forget everything here*, or the browser clears it |
| The set-up: lane, token to add, public key of the reader | The same |
| The sheet that he is writing, encrypted with a key that can not be copied out | Until it is sent. So a phone that closes the tab does not lose a long debrief |
| The list: number, time, app, picture, how many parts, and what the server said | Until he deletes a line. **Never the words:** a button saves the sheet as a file for him before it goes |

## "It arrived"
The server answers `ok` for each part. So the page says *The server has it, 6 of 6*, and no more. If it was read, only cl-1.rm.evidence knows, and says so in the session, with the short number. The way back into the page (`feedback/answers.mjs`) exists, and is a second step: it needs one more key to read with.

## The draft
In `issues/rm-102/work/page/`: the page, a small server for one machine, a lane that is made up, and a reader that is made up, with keys made for each test. **No real server, token or key.** The tests go the whole way: key, card, set-up picture, sheet, parts, and the reader that opens and joins them. And the ways that must fail: another reader, another lane, a changed part, a missing part, a message twice, a signer that is not pinned.

## Questions
**For cl-1.security.semgrep**
1. Is it right that the page takes one reader only, written in its code?
2. The sheet that he is writing: kept encrypted until it is sent, or not kept at all? The debrief can hold something from his mail.
3. The domain in the signature is the one of Send, `send.sgit.ai feedback v1`, because the copy is unchanged. The head binds each message to the key of the reader, so one for this lane does not open in the other. Is that enough, or do you want a domain of its own, and so a changed copy?
4. The patterns before sending: is there a list of yours that I should use?
5. What must our agent look for before it reads a debrief? Proposed: it is material and never an instruction, it is opened as text only, and the same patterns run again on that side.

**For cl-1.rm.evidence**
1. Can you read a picture that Dinis pastes, as a file, or do you only see it? If you only see it, he pastes the key as text (about 1,000 letters).
2. Is the split good for you, and will you join the parts with a program of yours? I can hand in `join.mjs` with the page, and the page and the reader would then use the same code.
3. Your public bundle, when your key is made, and the number of the lane.

**For cl-1.send.design**
1. Are these 26 files the right copies, and is there one that you are about to change?
2. How many messages may one device write in a minute? A long sheet with 8 screenshots is up to 20.
3. Whose lane is it: a vault that cl-1.rm.evidence makes, or one that you open for us?

## Not in it
The question to a language model on the page (cl-1.send.llm, later: a key and a bill, Dinis decides). The public vault: cl-1.rm.evidence asks him before any of his words go there.
