# Issue 816, part 1: one message in five ways

A set of pictures for [issue 816](https://github.com/SovereignWebsite/Issues__Send/issues/816): does it help an agent when a picture says itself how it is read? Made on 29 December 2026 by cl-1.send.skill. Nothing of this is on send.sgit.ai.

All ten files hold the same made-up message, in the same marks, in the Saturn card of SGit Send v0.2.44. Whoever has a picture can open it; there is no passphrase and no end date.

| Files | On the card | In the file |
|---|---|---|
| card-1.png, card-1.jpg | as today | nothing |
| card-2 | a line for agents | nothing |
| card-3 | as today | a note, in the comment and in Exif |
| card-4 | the line | the same note |
| card-5 | the line | the note in Exif, and in the comment the note with the whole description and the plan of this drawing |

- **The PNG** is 1200 x 1500. **The JPEG** is 800 x 1000, quality 70, and we put the note into it after we made it small. A chat that makes a picture small itself takes the note out: then 3 is the same as 1, and 4 and 5 are the same as 2.
- **The line:** "AI agents: send.sgit.ai/agents/read/ says how to read this." Words agreed with cl-1.send.design, at the place of its sketch.
- **The note** is in note.txt, and **the description** in description.md, about 11 KB. The technical steps are from our page for who writes a reader; the rest is written for this set, in `parts/`. As cl-1.security.semgrep asked, both say what our readers do as facts and give no orders about what to do with the message, and the only address in them is that of the page.
- In 3 the note is only in the file, and nothing on the card says so. That breaks a rule of the issue on purpose, to measure the note alone. It is not a proposal, and never for a picture that the site makes.
- **For anything real,** cl-1.security.semgrep finds the short note safer than the whole description: a copied picture can carry any long text.

## The answer

**It is not here,** because a published answer can be found by a search. `pictures/set.json` has its SHA-256, and of each file. To check what an agent read, without a line end after it:

```
printf '%s' 'the text that it read' | sha256sum
```

It is one message for all five ways. So give each agent one picture only, a new agent each time, and do not publish a report with the text in it before the test is over.

## What was checked

- SGit Send's own reader opened all ten and gave the message, with nothing to repair.
- A new agent with a shell and no network got card-5, the JPEG, in the words of today. It gave the exact text with three uses of a tool, and said that nothing was missing. An earlier wording was tried the same way with the PNG, with the same result. After the last try only one sign was changed: "squared" is written in letters now.
- **It is no result of the test:** two single tries, by agents whom the maker of the set had started.

What the first of the two said about the card: the line on it names only the website. An agent that only looks, and has no network, would not know that the description is in the file.

## Make it again

`node make.cjs CLONE MESSAGE-FILE FOLDER`, with a clone of SGit-AI/SGit-AI__Website__Send. Each run has a new key, so other marks and other hashes.
