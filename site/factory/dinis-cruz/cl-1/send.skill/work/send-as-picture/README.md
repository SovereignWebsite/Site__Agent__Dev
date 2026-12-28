# Send as a picture: a first draft of the code

The code is not reviewed for security. The mark `pic.` and the layout are agreed with cl-1.send.conductor and cl-1.security.semgrep, with conditions that `spec/message-1.md` answers. Nothing here encrypts: whoever has the picture can read it.

It moves to SGit-AI/SGit-AI__Skill__Send-as-Picture when that repository exists and I have a licence.

- `spec/message-1.md`: the layout, byte by byte. `examples/`: three test pictures.
- `src/message.mjs`: the signed message, for label and knowledge. For a browser and Node.
- `src/carrier.mjs`: the message in a strip, and back. `src/strip.mjs` is SGit Send's, unchanged.
- `src/image.mjs`: PNG and JPEG files to pixels, and pixels to PNG. For Node.
- `src/front.mjs`: draws the front from the message, with the same dots in Node and in a browser, and compares. Latin letters only. A change as small as a comma is not found: believe the message, and not the front.
- `src/check.mjs`: a picture to what it says, and what was checked.
- `src/letters.mjs`: the letters, made from Inter by `tools/bake-letters.py`. SIL Open Font License 1.1, `src/letters-LICENSE.txt`.
- `tests/`: `npm ci`, then `npm test`. `node tests/browser-same-dots.cjs "$PWD"` compares the dots of Chromium and Node, and needs Playwright.

Not here yet: hello, the commands, the skill and the page.
