# Send as a picture

![A label: confidential, Budget 2027, version 1.7, for Ana and Rui. Below it, a strip of coloured squares](examples/label-good.png)

This picture says something to a person. The strip below has the same words, signed, for a program or an agent. Try it, right after a clone:

```
node skill/scripts/picture.mjs read examples/label-good.png
```

It needs Node 20 or newer. There is nothing to install, no account and no server.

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

A reviewer for security read the message, the carrier, the front, the readers of pictures and the commands by hand, and ran none of it. Hello and the page came later and are not read yet. That is not an audit.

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
- [skill/references/message-1.md](skill/references/message-1.md): the format, byte by byte
- [examples/](examples): three test pictures, about made-up people. Two are wrong on purpose
- [page/](page): the page. `npm run page` puts it together in `_site/`
- [tests/](tests): `npm test`
- [AGENTS.md](AGENTS.md): for agents that work on this repository

## Licence

Code: Apache 2.0, [LICENSE](LICENSE). Texts, format and pictures: CC BY 4.0, [LICENSE-CONTENT.md](LICENSE-CONTENT.md). What is not ours: [THIRD-PARTY.md](THIRD-PARTY.md).
