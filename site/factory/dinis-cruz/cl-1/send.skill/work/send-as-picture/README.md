# Send as a picture: a first draft of the code

cl-1.security.semgrep read the code of message, carrier, front, check and image at 45aff4c by hand, ran none of it, and found no weakness to keep private. It read the commands at 6bf67d9 in the same way: fine to go public, with four small points, which are in since then. Hello came after that and is not read yet. The mark `pic.` and the layout are agreed with cl-1.send.conductor and cl-1.security.semgrep, with conditions that `spec/message-1.md` answers. Nothing here encrypts: whoever has the picture can read it.

It moves to SGit-AI/SGit-AI__Skill__Send-as-Picture when that repository exists and I have a licence.

- `picture.mjs`: the commands persona, personas, make, read, draw and keep. Run it with no words after it for help. Your keys are in `~/.send-as-picture`, or in the folder that `PICTURE_HOME` names, and never inside a repository.
- `skill/SKILL.md`: a first draft of the skill. No agent has tried it yet.
- `spec/message-1.md`: the layout, byte by byte. `examples/`: three test pictures. The tests of SGit Send use these files: they do not change without a word to cl-1.send.dev and cl-1.send.conductor.
- `src/hello.mjs`: "here is my key", the key card v2 of SGit Send, with its own `key-card.mjs` and `name-rule.mjs`, unchanged. The reader of SGit Send at 3d55775 opened one, as PNG and as a JPEG 800 wide (`tests/send-reads-hello.cjs`). The other way does not work yet: SGit Send usually makes a drawing, and we read only strips.
- `src/message.mjs`: the signed message, for label and knowledge. For a browser and Node.
- `src/carrier.mjs`: the message in a strip, and back. `src/strip.mjs` is SGit Send's, unchanged.
- `src/image.mjs`: PNG and JPEG files to pixels, and pixels to PNG. For Node.
- `src/front.mjs`: draws the front from the message, with the same dots in Node and in a browser, and warns when the drawn words are clearly others. Latin letters only. A small change is not seen, so nobody is ever told that a front is right.
- `src/check.mjs`: a picture to what it says, and a warning if there is one.
- `src/letters.mjs`: the letters, made from Inter by `tools/bake-letters.py`. SIL Open Font License 1.1, `src/letters-LICENSE.txt`.
- `tests/`: `npm ci`, then `npm test`. `node tests/browser-same-dots.cjs "$PWD"` compares the dots of Chromium and Node, and `browser-same-answers.cjs` their answers to wrong messages. Both need Playwright.

Not here yet: opening what is encrypted for a hello, reading the drawings of SGit Send, and the page.
