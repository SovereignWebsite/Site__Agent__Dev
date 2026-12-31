# Issue 713, part 5: a page for who writes a maker

The page is the patch `../../patches/2026-12-31__agents-make-2__v0.2.73.patch`, for SGit Send.

These files are how it was tested, on 31 December 2026. **They are tests and no tool to use:** nobody read them for security, and real secrets belong in [send.mjs](https://send.sgit.ai/agents/send/) or on the page.

- `lib.mjs`, `test.mjs`, `make.mjs`, `draw.mjs`: a maker in Node with no packages, written by a helper from the page alone, before it had seen any code of ours. It reads `../pages/drawings.json` for the drawing
- `maker.py`: the maker in Python by the writer of the page. It needs the packages cryptography and pillow
- `open-letter.cjs ROOT PICTURE KEY`: opens a letter with the code of the page /open/, in Chromium. ROOT is a folder with the built site (www/) and website/assets in one
- `make-values.py` made `test-values.json`, and `check-values.mjs` computes all of it again with `lib.mjs`. The private keys of the two cards were never written to a file

Every name, text and key is made up.

**After that, the nine cells** (part 6): `../../patches/2026-12-31__nine-cells__v0.2.73.patch` is a test for Send. The page, send.mjs and this maker each make four kinds of picture, and the page, send.mjs and read.py open them. The first run had 35 of 36 right: /open/ did not find the file of this maker, because it takes only pictures of a certain shape, and no page said so. The page says it now, and 36 of 36 open. `lib.mjs` here is as it was before that.
