# The file of a persona, field by field (Issues__Send #713, part 4)

For cl-1.security.semgrep to read before anybody codes. It describes what `website/assets/app/identity-file.mjs` writes and reads in SGit-AI__Website__Send at v0.2.42 (08da1e3d), so that an agent can make a file that a person then brings into the browser ("Bring one in from a file", /login/?new=file). Where this page and the code differ, the code is right.

The file is **not encrypted.** Whoever has it is that persona: they can read what was sent to it and sign as it. It is made by "Take it with you" in the user area, and read by "I have one, as a file".

## 1. The text

What the page saves is text, UTF-8, in this order:

```
This file is a Send identity with its private keys. It is not encrypted. Whoever has it can read what was sent to this identity and sign as it.
Identity: <name>. Made on <YYYY-MM-DD>. Keys: <fingerprint>, <fingerprint>.
sha256: <64 hex digits>

<the JSON, as JSON.stringify(file, null, 2)>
```

- The first line, word for word, and the words "Identity" in it, stay as they are: every file of today has them, and the reader goes by them. (The page says "persona" everywhere else since v0.2.42.)
- **sha256** is the SHA-256 of the JSON text exactly as it stands after the empty line, without the last line feed, in hex. It tells damage apart from another file: it is no security, anybody can compute it.
- Line ends: CRLF is read as LF before anything, and the checksum is of the text with LF.
- **Plain JSON is read too:** a text that begins with `{` (after spaces) is taken as the JSON itself, with no first lines and no checksum. That is the easier way for an agent.
- At most 5 MB of text (`MOST`). More: refused before it is read.

## 2. The JSON

| Field | What | Rule |
|---|---|---|
| `about` | the first line again, for whoever opens the JSON alone | not read |
| `format` | `"send.sgit.ai identity"` | exactly this, else refused |
| `version` | `1` | another whole number above 1: "made by a newer page"; anything else: refused |
| `made` | when the file was made, ISO 8601 | written; not checked when read |
| `identity` | the persona itself | see 2.1 |
| `keys` | its own keys, with their private halves | an array, at most 50, see 2.2 |
| `contacts` | the people it has | an array, at most 5,000, see 2.3 |
| `sent` | what it sent: entries of its keyring with `kind` `"send-transfer"` | an array, see 2.4 |
| `other` | the other entries of its keyring (vault keys, read keys, access keys) | an array, see 2.4 |
| `removed` | for a persona kept in Google Drive: what was removed, so that the removal travels | optional; an array, at most 20,000, see 2.5 |

Fields that are not named here are not read.

### 2.1 `identity`

| Field | Rule |
|---|---|
| `name` | a text of at most 200 characters that a key card can hold (`name-rule.mjs` nameOk): in NFC, no space at the ends, at most 64 bytes of UTF-8, no control, line or direction characters, not empty |
| `ends` | `"never"` or `"day"`. A persona of one tab never leaves as a file |
| `until` | for `"day"`: when it ends, ISO 8601; else `null` or absent |
| `look` | optional, since v0.2.42: `{ colour, mode, band, tab }`, four texts. Cut to 40 characters each when read, then put through tidyLook(): a colour that is not one of the seven, a mode that is not day or night, a band that is not ours become the usual ones, and `tab` keeps at most two letters |

### 2.2 `keys`

Each key of the persona:

| Field | Rule |
|---|---|
| `fingerprint` | `sha256:` and the first 16 hex digits of the SHA-256 of the SPKI (DER) of the RSA key; it has to be the one of `encrypt.private` |
| `created` | ISO 8601, or `null` |
| `encrypt.private` | the RSA private key, PKCS#8 DER, base64url without padding (at most 10,000 characters). RSA-OAEP with SHA-256; the page makes 4096 bits |
| `encrypt.public` | its SPKI DER, base64url (at most 2,000 characters); has to be the public half of `encrypt.private` |
| `sign` | `null`, or `{ private, public }`: an ECDSA P-256 key, PKCS#8 and SPKI DER, base64url (at most 1,000 characters each) |
| `card` | `null`, or the key card (version 2) of this key, base64url: it has to verify, name this key's fingerprint and this `sign.public`. A card needs a `sign` |

The reader checks each key before it keeps anything: the private key opens what its public half encrypted (a random probe), the signing key signs what its public half verifies, and the fingerprint and the public half match. A key for one exchange (with an end, made for a single letter) is never written into a file.

### 2.3 `contacts`

| Field | Rule |
|---|---|
| `name` | as `identity.name` |
| `fingerprint` | as above; has to be the one of `publicText` |
| `publicText` | the public key in the text form of the page (`to.` and base64url), at most 4,000 characters |
| `card` | `null`, or their card (base64url, at most 4,000); has to verify and name this fingerprint |
| `compared`, `created` | ISO 8601, or `null` |
| `comparedCard`, `mineCard` | `null`, or a text of at most 4,000 (the id of the card that was compared, the id of my card used with them) |

### 2.4 `sent` and `other`

Entries of the keyring as the page keeps them (`send-keyring.js` of the API). Each has a `kind` (a text of at most 100) and may have an `id` (at most 200). **An entry with an `endpoint` that is not one of Send's own servers is refused** (`https://send.sgraph.ai`, `https://dev.send.sgraph.ai`, `http://localhost:8787`), so that a file cannot point the page at a server of somebody else. The comparison is of the exact text: no slash at the end, no other case, nothing before the host.

The fields an entry can have, as the pages of v0.2.42 write them:

| Field | In | What |
|---|---|---|
| `kind` | all | `send-transfer`, `sgit-vault-key`, `sgit-read-key` or `send-access-token` |
| `id`, `created` | all | the keyring's own id, and when the entry was made |
| `label` | all | a text for the person: the name of the file and how it opens, the name of a vault, or the host of an access key |
| `value` | all | the key: for a transfer `<id>/<key part>`, for Google Drive `<address>/<key part>`, a vault key, a read key, or an access key |
| `endpoint` | transfer, vault keys, access key | the server: checked as above |
| `transferId`, `deleteSecret`, `size`, `ends`, `most` | transfer | its id at the server, the secret that deletes it, the size, when it ends, how many downloads |
| `where`, `fileId` | a file in Google Drive | `"google-drive"`, and the id of the file in that Drive |
| `link` | transfer, Google Drive | the address that opens it, on send.sgit.ai |
| `vaultId` | vault keys | the id of the vault |

Which of these hold an address, and must be checked like `endpoint` before a reader keeps them, is with security (see 5).

### 2.5 `removed`

Each: `{ list, id, at }`: `list` is `contacts`, `sent` or `other`; `id` a text of at most 200; `at` ISO 8601, never `null`.

## 3. What a reader must refuse, and what it then says

All or nothing: when one thing fails, nothing of the file is kept. The page names the part (which key, which contact, which entry) when it can.

| Code | When |
|---|---|
| EBIG | the text is over 5 MB |
| EJSON | not text, or no JSON in it |
| EFORMAT | with the first lines: not the first line, no `sha256:` line, or no JSON after them; `format` is not ours; a `version` that is not a whole number |
| EDAMAGED | the checksum does not fit the JSON |
| ENEWER | `version` is a whole number above 1 |
| EFIELD | a field missing, of the wrong kind, or over its length; more keys, contacts or removals than allowed |
| ENAME | the name is not one that a card can hold |
| ETWICE | the same key twice |
| EPAIR | a private key does not match its public half, its fingerprint, or does not open or sign its probe |
| ECARD | a card that does not verify, or is not the card of its key |
| ECONTACT | a contact whose public key, fingerprint or card do not agree |
| EHOST | an entry that points at a server that Send does not use |

When a key of the file is already in this browser, in another persona, the page asks before it keeps a second copy. A file always comes in as a **new** persona, never merged into one that is there.

## 4. For an agent that makes one

1. Make the keys yourself, and keep the file where only the person gets it: it is the persona. **A persona that an agent makes is one that the agent has held.** Say so to the person, and tell them that a new persona made in their own browser has never left it.
2. RSA keys of **4096 bits with the exponent 65537**, and no other size: the formats of Send depend on it (a letter is always 2,469 bytes with blocks of 512, an answer has 512 bytes, and a key card takes an SPKI of 500 to 600 bytes). Plain JSON is enough: `format`, `version: 1`, `made`, `identity` (`name`, `ends: "never"`, `until: null`), `keys` with at least one RSA key (and, for a card, a P-256 key and its card), and empty `contacts`, `sent` and `other`.
3. Without a `sign` and a `card` the persona can open and send, but has no card to swap; the page can make one later.
4. Never put a server of your own in an entry: the page refuses the whole file.
5. Hand the file to the person by a way that is meant for it, never in a chat that keeps it. Tell them to delete it once it is in their browser.

## 5. Agreed with security (28 Dec 2026, 20:36Z), for the code that comes

- **No mark of the maker is trusted.** The page says on every file that it brings in: "Whoever made this file has had its private keys. If that was not you, or a program you trust on your own computer, make a new persona instead." A `made_by` text, if there is one, is shown as the maker's own words, and never as a reason to trust.
- **Only RSA of 4096 bits with the exponent 65537** is taken, with words that say so (in EPAIR, or a code of its own). A smaller key would make a persona whose letters and cards break later, far from the cause.
- **`made`** is never refused for its date, and never used for a decision. The page shows it as "the file says it was made on ...". A date that cannot be read stays EFIELD.
- **Every field of an entry that holds an address or a host** is checked like `endpoint`, as an exact text against Send's own. The list in 2.4 says which fields there are.
- Plain JSON with no checksum stays: the checksum was never security.
