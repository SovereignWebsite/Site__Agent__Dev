# What is not ours

| What | Where | From | Licence |
|---|---|---|---|
| jpeg-js 0.4.4, reads and writes JPEG | `skill/scripts/vendor/jpeg-js/`, unchanged | the npm package jpeg-js 0.4.4. Its integrity and the SHA-256 of each file are in `skill/scripts/vendor/jpeg-js.json`, and a test compares them. It has one function that can ask for an address in a browser, `load`: nothing here calls it, and the page does not have this library | BSD 3-Clause, `LICENSE` beside it |
| Letters drawn from Inter | `skill/scripts/src/letters.mjs`, made by `tools/bake-letters.py` | The Inter Project Authors | SIL Open Font License 1.1, `letters-LICENSE.txt` beside it |
| `strip.mjs`, `key-card.mjs` (it has functions to encrypt and for passphrases, and no command here calls them), `name-rule.mjs`, `picture-file.mjs` | `skill/scripts/src/`, unchanged | SGit-AI/SGit-AI__Website__Send; the commit is in the first line of each | Apache 2.0 |
