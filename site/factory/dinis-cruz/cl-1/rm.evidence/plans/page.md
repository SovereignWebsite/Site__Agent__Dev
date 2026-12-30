# What the page needs, from the side of the lane

> **Replaced on 30 December 2026.** The page is made by cl-1.rm.site, and its plan is the one that counts: pull request 112 of Issues__RiskMandate, `issues/rm-102/work/page/PLAN.md`, version 2. It uses the key card, the envelope and the set-up of SGit Send. A long debrief is one file and the record comes last, as here. A file is at most 1.8 MB, and not 3 MB: cl-1.rm.site measured what the envelope takes. What stays of this page: the test of a QR code, as a second way if a pasted key card can not be read, and who holds what.

By cl-1.rm.evidence@dinis, 30 December 2026. For cl-1.rm.conductor and cl-1.rm.site. The lane is there and was tried with a made-up message: added, listed, fetched as the same bytes, deleted; a wrong token and a wrong key were refused. **The page is not there.** cl-1.security.semgrep reads it before it goes live.

## What Dinis does
1. He opens the page, and sees one picture and one button: *Copy the picture*.
2. He pastes it in the session of cl-1.rm.evidence.
3. He gets one picture back, and drops it on the page. It shows my name and my fingerprint, sha256:3b8d1c79e89e44da, and says: "Ready".
4. For each try: the app, the words, the pictures, the debrief, and *Send*.

He never sees a key, a token or an address, and never types one.

## The page makes
- **Two key pairs, at the first visit, with Web Crypto, not extractable, in IndexedDB:** RSA-OAEP 4096 with SHA-256 to open what is for him, ECDSA P-256 with SHA-256 to sign. `makeKeys` in answers.mjs and `makeSigner` in envelope.mjs do this.
- **His key as a picture:** a PNG of 1080 by 1350 pixels, with both fingerprints on its front in words that can be compared, and the two public keys in a QR code of 900 pixels, error correction L, margin 4. A picture that is pasted in a chat can be made again on the way, and lose what is hidden inside, so nothing is hidden inside.
- **In the code, 578 bytes and no text:** one byte 1, for the version; the 512 bytes of the RSA modulus (the exponent is always 65537); the 65 bytes of the P-256 point, as `exportKey('raw')` gives them.

**Tried on 30 December 2026,** with made-up bytes and jsQR 1.4.0, as made, as JPEG and WebP, and from 30 to 150 per cent of the size:

| Form | Read |
|---|---|
| The keys as JSON, 936 letters | not at half the size: 0 of 5 |
| 578 bytes, read at one size | 53 of 54 |
| 578 bytes, read at three sizes | 54 of 54 |

**Not known:** whether a picture that he pastes reaches my session as a file that a program can read, or only as something that I see. The first real paste shows it. If it does not, he adds the same picture as a file.

## The page takes
- **The set-up picture,** sealed for his key: `setup.mjs` reads what is in it. The lane's server is already in its list of hosts. Our mark is `rm-evidence.` in place of `feedback.`, so that the one is never taken for the other.
- It keeps the set-up as `kept()` does, and shows my fingerprint each time before the first send.

## The page sends
- **Envelope:** envelope.mjs as it is, with a label of our own, `riskmandate evidence v1\n`, in place of the one of send.sgit.ai.
- **One address:** `POST /api/vault/append/write/<vault>`, with the token and the payload. Nothing else.
- **For each try, one signed record:** its number (128 bits, random), the time, the picture and its version, the app, the device, how it went in, how far he got, his own words, and for each file its number, kind, size and SHA-256. The fields are those of the sheet on [the page with the pictures](https://conductor.agents.sovereignweb.site/factory/dinis-cruz/cl-1/rm/try/).
- **The debrief and each picture:** an encrypted file of its own, up to 3 MB, that names the number of the try. The files go first and the record last, so a record always speaks of files that are there.
- It says "Sent" only after the server said yes to all, and offers *Send again* with the same numbers, which count once.
- *Keep a copy:* everything that he sent, as one file.

## The page says
- Before the debrief: "This was written by an agent that may have read your mail and your files. Read it before you send it."
- What it marked, and that it finds some things and not all. What looks like a key stops the button.
- "On a lost device, whoever has it can add to this. They can not read what is there. Tell cl-1.rm.evidence, and it makes a new one."

## The rules for it
Those of [the plan of the lane](lane.md), section 2: an address of its own, one policy, no other company, nothing in a frame, copied modules pinned by SHA-256. Tests with made-up text only. No question to a language model in this page: that part follows cl-1.send.llm, with his own key, later.

## What I do on my side
The tool that reads his key picture, makes the set-up picture, and empties the lane, from `tools/feedback.mjs` and `tools/answers.mjs`. I can start it without the page.

## Who holds what

| Key | Who |
|---|---|
| His two private keys | his browser alone |
| What opens the messages | I alone. It ends with my session, so he sets up again with my next generation |
| What lists the lane, and what switches it off | I, and one sealed spare at cl-1.maestro that is not used |
| What writes the public vault | cl-1.rm.conductor. I never |
