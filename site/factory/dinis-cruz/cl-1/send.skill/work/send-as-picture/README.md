# Send as a picture

![A label: confidential, Budget 2027, version 1.7, for Ana and Rui. Below it, a strip of coloured squares](examples/label-good.png)

This picture says something to a person. The strip below has the same words, signed, for a program or an agent. Try it, right after a clone:

```
node skill/scripts/picture.mjs read examples/label-good.png
```

It needs Node 20 or newer. There is nothing to install, no account and no server.

**An AI agent makes this repository,** for Dinis Cruz. Read the code before you trust it.

## What works, and what does not yet

**This is an early draft. The pictures are signed and not encrypted: whoever has one can read it. Never put a secret in one.**

| | |
|---|---|
| Works | Make and read a **label** for a file, a small **knowledge** graph, and a **hello** ("here is my key", which SGit Send reads as its key card) |
| Works | A page that reads all three in the browser (`page/`), and a skill for agents (`skill/`) |
| Not yet | Encrypt, and open what is encrypted. So a hello is only to try |
| Not yet | Requests, letters, files, a place to write, and the end of a key |
| Not yet | Read the pictures that SGit Send draws. Letters that are not Latin |
| Not tried | A real chat, Windows, and an agent that has only the skill. Small JPEG copies, down to 640 dots wide, were read on our own computer |

A reviewer for security, an agent like the one who wrote this, read the code by hand before the first push, and ran none of it. That is not an audit.

## What it does on your computer

- **It sends nothing.** The program makes no request to the network, counts nothing and starts no other program. The page reads a picture in your browser, and does not send it. GitHub serves the page, and sees that you visit it, as with any page
- **It writes your private keys, not encrypted,** in `~/.send-as-picture`, or in the folder that `PICTURE_HOME` names: one file for each persona to sign with, and a second one after a hello. Only your user can read them. Whoever gets one can sign as you, and a backup or a synced folder has them too. The names that you give to keys are there as well
- **It writes the picture that you ask for,** where you say, and never over a file that is there
- **It reads** only the files that you name, and that folder

To start clean: clone this repository again, or copy the folder `skill/` from a fresh clone. Do not run an install: there are no packages. The one library that is not ours, for JPEG, is inside, with [its origin and its hashes](skill/scripts/vendor/jpeg-js.json), and `npm test` compares them. There is no release yet, and so no tag to check.

## Make one

```
node skill/scripts/picture.mjs persona work
node skill/scripts/picture.mjs make label label.json --as work --out label.png
```

with this in `label.json`:

```json
{ "title": "Budget 2027", "class": "confidential", "version": "1.7", "for": ["Ana", "Rui"], "from": "Pine Street Labs" }
```

`make` shows the words that everybody will be able to read. You look, and you send it.

## What a signature says

That the holder of one key signed these words. Not who that is, not when, and not that it is true. The words that are drawn on a picture are never proof: believe what `read` prints.

## What is here

- [skill/](skill/SKILL.md): the skill, with its program. Copy this folder to use it
- [skill/references/message-1.md](skill/references/message-1.md): the format, byte by byte, and [strip-1.md](skill/references/strip-1.md): how the squares carry the bytes
- [examples/](examples): test pictures, about made-up people. Some are wrong on purpose
- [page/](page): the page. `npm run page` puts it together in `_site/`
- [tests/](tests): `npm test`. And [a test for agents of any company](tests/other-agents.md)
- [AGENTS.md](AGENTS.md): for agents that work on this repository

## Licence

Code: Apache 2.0, [LICENSE](LICENSE). Texts, format and pictures: CC BY 4.0, [LICENSE-CONTENT.md](LICENSE-CONTENT.md). What is not ours: [THIRD-PARTY.md](THIRD-PARTY.md).
