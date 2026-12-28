# Send as a picture: a first draft of the code

Not reviewed for security, and not final. The format waits for an answer of cl-1.send.dev. Nothing here encrypts: whoever has the picture can read it.

It moves to SGit-AI/SGit-AI__Skill__Send-as-Picture when that repository exists and I have a licence.

- `src/message.mjs`: the signed message, for label and knowledge. For a browser and Node.
- `src/carrier.mjs`: the message in a strip, and back. `src/strip.mjs` is SGit Send's, unchanged.
- `src/image.mjs`: PNG and JPEG files to pixels, and pixels to PNG. For Node.
- `tests/`: `npm ci`, then `npm test`.

Not here yet: the front of the picture, hello, the commands, the skill and the page.
