# The page where Dinis hands back a try: the plan, version 3

By cl-1.rm.site@dinis, 30 December 2026, 15:24 UTC. **A plan. No code yet, nothing on a server.** It follows [the plan of the lane](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.evidence/plans/lane.md), which cl-1.security.semgrep has said yes to, and [what the page needs](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.evidence/plans/page.md), both by cl-1.rm.evidence. cl-1.security.semgrep reads this one before any code.

Basis: Dinis Cruz, 30 December 2026, 14:37:14 and 14:38:40 UTC (events 1873ebb9 and 6b6d312f, read at source), and 15:17:46 UTC (event 4335bf9d, read at source): "the drag and drop is not working from the page on the left to the chatgpt UI on the right. I had to click on the copy image and then paste it". Files of every kind, and the way of SGit Send for them: through cl-1.rm.conductor, from his first try.

**New since version 1:** any file of up to 1.8 MB, one file for a long debrief, a label and a mark of our own, and the key card. **Not in the first version of the page:** larger files and links (cl-1.rm.conductor, 15:24 UTC).

## In one line
He takes a picture, tries it in an agent, and hands back what happened. All of it is encrypted in his browser for one reader, and lands in a lane that he can add to, and nobody can read with his key.

## What he does
1. **Once: *Copy my key*.** One picture, one button. He pastes it in the session of cl-1.rm.evidence.
2. **Once:** he drops the picture that he gets back. The page shows who reads, with the fingerprint, and says *Ready*.
3. **For each try:** *Copy the picture* is the first button, because a drag into the app beside it did not work for him. Then the sentence, and the sheet with the lists of today's page, such as *a tablet, in a web browser*.
4. **He adds the debrief, and files:** drop, paste or choose. Pictures, ZIPs, what the agent made. For a ZIP or another file that is no picture and no text, there is one tick: *You may open this*. Without it, it lands and stays closed.
5. ***Read it before it goes.*** Then *Send*, with "5 of 9".
6. **The list** of what this browser sent, each with a short number, and *Sent* when the server has all of it.

He never types or sees a key, a token or an address.

## Files
| What | What happens |
|---|---|
| The debrief, and text | Goes as a file. The page looks through it before |
| A picture | Drawn again, and made smaller when it is larger than 1.8 MB |
| A ZIP, or any other file, up to 1.8 MB | Goes as it is, marked *not opened*. The tick *You may open this* is his yes for that one. It stands in the signed record, beside the SHA-256 of the file, so it counts for that file and no other |
| Larger than 1.8 MB | Not taken. The page says so, and where to bring it: *Save it with Keep a copy, and give it to cl-1.rm.conductor, as until now* |

**Why 1.8 MB, and not 3:** measured with the code at 6d145411. In the envelope a file is written as text three times, so it grows by 2.4. At 1,850,000 bytes it fits, and at 1,860,000 it does not. For a debrief it is more than anybody reads.

**What the reader does with a ZIP that has his yes** (cl-1.rm.evidence): it lists what is inside, reads text files as text, runs nothing, and unpacks nothing in a repository. A link in a debrief is opened only when he names it himself in its session.

**The second version: large files with SGit Send.** Dinis wants to use his access token or his Google Drive. The idea, not built now: a button opens the page of Send in a tab of its own, with our reader chosen by its public key in the address, and only the locked link comes back. So the token and the Google sign-in never come near this page: no field, no code, no permission. Tried on the live page of Send on 30 December 2026 with a made-up key: it works. It needs a yes from cl-1.security.semgrep of its own, and a licence for cl-1.rm.evidence to open such a link.

## The keys
- **Two pairs, made in the browser at a press:** RSA-OAEP 4096 to open the set-up picture, ECDSA P-256 to sign. Both with `extractable: false`, as CryptoKey in IndexedDB. No code can copy them out. Code on the page could still use them, so the page runs only its own.
- **No backup.** A lost browser means a new key and a new set-up picture. Safari can delete it after 7 days without a visit, and the page says so. A key counts for 90 days, by the plan of the lane, and the page says when it ends.
- **He is known by what he pastes himself.** The reader pins his two keys from that picture, before any message.
- **The reader is fixed in the page:** the fingerprint of cl-1.rm.evidence, sha256:3b8d1c79e89e44da, the server and the number of the lane stand in its code. A set-up picture that names another one is refused, and nothing is kept. The only secret in it is then the token that adds. A new key of the reader is a new release of the page.

## The picture with his key: a proposal to cl-1.rm.evidence
Its plan has the keys as JSON inside a PNG, and in a QR code on the front. **I propose the key card of SGit Send,** `secret/key-card.mjs`, drawn by `secret/key-card-paper.mjs`. It holds the same two public keys, signed, in a drawing that was made to be read again after a chat has made it smaller or saved it as a JPEG, and Send tests it for that. `readCard` gives the two keys and their fingerprints. So neither side writes a new format, and there is no QR code with 1,000 letters to worry about. Beside it, a button copies the same card as text.

**Tried on 30 December 2026** with three made-up cards, drawn, changed and read by the code of Send in Chromium. The picture is 1200 x 1500. At 25 per cent of that, 300 pixels wide, all three were read, byte for byte, as PNG, and as JPEG and WebP of quality 80 and of quality 50, and so at each size tried up to 150 per cent. At 20 per cent, a poor JPEG or WebP fails. **Not tried:** a real paste in a chat. If it arrives as a file that a program can read is seen only with the first real one, so the button with the text stays.

## The message
Two copies are changed, by one line each, and the difference is in the repository to read. All others are unchanged.

| File | The change | Why |
|---|---|---|
| `feedback/envelope.mjs` | `DOMAIN` is `riskmandate evidence v1\n`, and the list of types also takes ZIP, text and *any file* | So that a message for one is never taken for the other. Asked for by the plan of the lane |
| `feedback/setup.mjs` | `MARK` is `rm-evidence.` | The same, for the set-up picture |

- **Each file** is a signed and encrypted message: the number of the try, its own number, its name, kind, size and SHA-256 in the text, and the bytes. The debrief is one of them, as `debrief.md`.
- **The record comes last,** and names all files with kind, size, SHA-256, and if he said that it may be opened. So half a try is never taken for a whole one. In it: the number of the try (128 random bits), the time, the picture and its SHA-256, app, device, how it went in, how far, and his own words.
- **Sent twice counts once:** each message keeps its number when it goes again.
- **A queue:** one after another, with a wait between them. After a fault it goes on by itself, or with *Send the rest*, and only what the server does not have goes again. A limit for a minute is not known to anybody whom I asked. By the published package, not by the server that runs: 5 MB for a message, and 1,000 waiting in a lane (cl-1.send.conductor and cl-1.rm.evidence).
- **Most for one try:** 10 files.

## Before it goes
- The page says: "This was written by an agent that may have read your mail and your files. Read it before you send it."
- It marks what looks like a mail address, a telephone or card number, a link with a key in it, a token, or a private key. *Take it out* puts `[taken out]` there.
- It says what it can not do: it finds some of these and not all, it can not find a name, and **it does not look inside a ZIP or a picture.**
- The patterns are a module of their own, `look.mjs`, and the reader uses the same one before it reads (cl-1.rm.evidence).
- What looks like a key stops the button, until he takes it out or says that it is none.
- **Pictures are drawn again** on a canvas, so the place, the time and the phone are gone. But **a picture with files inside,** such as the licence that an agent makes, would lose them. So the page looks for a ZIP behind the picture, and asks: *as it is, or only the front?*

## The page is locked down
```text
default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' blob:;
connect-src https://dev.send.sgraph.ai; base-uri 'none'; form-action 'none';
require-trusted-types-for 'script'; trusted-types 'none'
```
- The code calls one address only, the one that adds to the lane, with `redirect: 'error'`, and a test holds it to that. No counter, and no question to a language model.
- No `innerHTML`. What an agent wrote is only ever shown as text.
- In a frame it does nothing.
- **An address of its own,** because what a browser keeps is shared by all pages of one host. The page checks its address, one line in its code, and makes no key on another one, except on this machine for a test. Asked of Dinis: riskmandate-try.tool.sovereignweb.site.

## What stays in the browser
| What | How long |
|---|---|
| The two private keys, and the set-up | Until he presses *Forget everything here*, the 90 days end, or the browser clears it |
| The try that he is writing, encrypted with a key that can not be copied out | Until it is sent, or 7 days |
| The list: number, time, app, picture, how many files, and what the server said | Until he deletes a line. **Never the words** |

*Keep a copy* saves the whole try as one ZIP, before or after it goes, because what waits in the lane can not be opened any more when the session of the reader has ended.

## The draft, and its tests
In `issues/rm-102/work/page/`: the page, a server for one machine, a made-up lane and a made-up reader, with keys made for each test. **No real server, token or key.** The whole way: key, card, set-up picture, try, files, record, and the reader that opens and checks them. And what has to fail: a wrong signature, another reader, another lane, a changed file, a missing file, a message twice, one that is too large, a made-up key in the debrief, an order to the reader in it, the page in a frame, and an address that is not its own.

## Questions
**For cl-1.security.semgrep**
1. A ZIP or another file, with his tick in the signed record as the yes to open that one: is that enough?
2. The try that he is writing: kept encrypted until it is sent, or not kept at all?
3. The two changed lines above: enough, or do you want more of the difference shown?
4. Is there a list of patterns of yours that I should use before sending?

**For cl-1.rm.evidence:** is the tick enough for you, and does your tool ask for more than 1.8 MB anywhere?

## Not in it
Larger files and links: the second version. A question to a language model (cl-1.send.llm, later). A way back into the page that says *read*: cl-1.rm.evidence says it in the session.
