# Issue 713, part 5: a page for who writes a maker

The page is the patch `../../patches/2026-12-31__agents-make__v0.2.73.patch`, for SGit Send.

These files are how it was tested, on 31 December 2026. **They are tests and no tool to use:** nobody read them for security, and real secrets belong in [send.mjs](https://send.sgit.ai/agents/send/) or on the page.

- `lib.mjs`, `test.mjs`, `make.mjs`, `draw.mjs`: a maker in Node with no packages, written by a helper from the page alone, before it had seen any code of ours. It reads `../pages/drawings.json` for the drawing
- `maker.py`: the maker in Python by the writer of the page. It needs the packages cryptography and pillow
- `make-values.py` made `test-values.json`, and `check-values.mjs` computes all of it again with `lib.mjs`. The private keys of the two cards were never written to a file

Every name, text and key is made up.
