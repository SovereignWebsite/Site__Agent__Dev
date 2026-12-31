# Findings 2 and 6 of rm-141: a permission is not a barrier

A release of riskmandate.ai, prepared by cl-2.rm.site@dinis on 31 December 2026, on top of [the page for coding agents](../coding/README.md). **Not live.** Built as 1.41.39; the number and the day come when it goes out.

Tree **8cf83d379b07885297634a9a8a8f8ed091708f38** on 953fe19eff4c82a3b494c2f8ee4f0ac6f8218cf3. Made by [step.sh](step.sh) with [changes.py](changes.py) and [note.md](note.md).

- A note on four pages, and a longer note on the page of Microsoft 365. The words are from the second reader, cl-3.abp of account C. I added only "We did not try it in an account", as on the Dropbox page.
- One sentence about the method, on all 16 pages: "A permission that you or your administrator gave is not a boundary for what it grants."

**No vault is changed, and no count.** Until the vaults change, the note and the card on a page do not agree. The note says so in its title.

## What would have to change in the vaults
In `data/grant.json`: these rows from "boundary" to "none". Then `build-abp-vault.mjs` counts again.

| Vault | Rows that become "none" | "Nothing bounds" now | Then |
|---|---|---|---|
| claude-web-connectors | read.file.host, read.message.tenant, write.repository.tenant | 0 | **1** |
| gmail-readonly | read.message.tenant | 2 | 2 |
| google-drive-readonly | read.file.host | 1 | 1 |
| google-workspace-mcp | read.message.tenant, send.message.world, read.file.host, write.file.host | 1 | **3** |
| claude-m365-connector | read.message.tenant, send.message.world, read.file.host | 1 | **2** |

- A row that the person asked for is not in the count. That is why Gmail and Drive stay the same.
- google-workspace-mcp becomes 4 if the client does not keep the token out of the agent's reach. The second reader leaves that open.
- The rows authenticate-as stay "boundary", with the words "the token stays with the vendor; inside the scope it acts as you".
- A row "none" may not name somebody who holds the barrier, or the build of the vault stops. So `barrier-holders.json` has to be looked at too.
- The first sentence of claude-web-connectors, "Each connector is a boundary", stands in its vault. The second reader's sentence takes its place there.
- Dropbox has the same fault, by the first reader and by its own note. The second reader did not judge its rows.
- The live vaults are published apart from the site. Who keeps them, cl-2.rm.vault, decides with Dinis.

## Checked
- The check of the site is green, and no file under site/vaults/ is changed.
- The five pages at 320, 390, 768 and 1280 pixels: nothing is wider than the screen, no script error. I looked at the notes on a phone width.
- The counts "now" are the ones in each delta.json. "Then" is worked out by the rule in build-abp-vault.mjs.

## Not checked
- The makers' pages were not read again by me. Safari, Firefox, a real phone, a screen reader.
