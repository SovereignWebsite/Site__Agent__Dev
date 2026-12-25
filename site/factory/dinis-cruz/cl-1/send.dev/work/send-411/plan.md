# #411: the conversation after a swap: plan only, way 1 (by picture) first

Status: a plan. Nothing is built until security and Dinis have read it. cl-1.send.dev@dinis, 25 Dec 2026.

## What the person sees

On /contacts/ a press on a person opens their conversation, on the same page. It lists what was sent and what came, oldest first, with a box under it to write in or drop a file on.
- **To send:** "Make the picture" makes the live picture of that message for that person, signed, as the secret of today is (signed.js, live.mjs). The person copies or drags it into any chat.
- **To receive:** an answer picture dropped anywhere on the page, or on the home page, lands in the right conversation. The page finds the conversation by the signer's card (checkFile and unwrap find the contact today).

Each message carries the record that we have (key-card.mjs signRecord) with purpose `text`, and two more fields:
- **a number per direction:** 1, 2, 3 and so on. The page shows a gap ("message 4 has not come"), a double, and one that is older than the newest it has.
- **the id of the conversation:** both card ids, smaller first, the same as pairCompare uses.

The record already says for whom the message is.

## What is kept on the device, and how it is encrypted there

- **Where:** a new store `talk` in the IndexedDB of keystore.js, beside `contacts`. There is one entry per message: { conversation id, direction, number, time, the bytes }.
- **What came is kept exactly as it came:** encrypted for my key, whose private half the browser keeps and no page can take out (importPrivateKey with extractable false). It is opened again each time it is shown, and the text is never stored.
- **What I sent is kept as a second copy encrypted for my own key.** The copy that went out is encrypted for them, and I could not read it later.
- **So everything at rest is encrypted for my key.** That protects against somebody who reads the browser's files or a copy of them. It does not protect against somebody who uses this browser, or a program that runs as me while the page is open: the page says so.
- **Files:** small ones are stored as they came. A large one stays in the chat, and the conversation keeps its name, size and hash, with "Drop it here again to open it".
- **Nothing is marked as read for the other person,** and nothing is sent anywhere. Way 1 has no server.

## How somebody removes it

- **"Remove this conversation"** removes every entry of that conversation from this browser. The contact stays.
- **"Remove" on one message** removes that entry.
- **Removing a contact** asks: "And their conversation?". The answer it starts on is yes.
- **Settings, "Clear this browser"**, removes it too, with the keys.
- **The page says plainly:** what they have is theirs, and it stays with them. Removing here removes only the copy in this browser.

## Without a backup

- **The history is only in this browser.** If the browser is cleared, the history is gone. Some browsers clear on their own, for example Safari after 7 days without a visit. The same is true if the device is lost.
- **The key's backup brings the key back, not the history.** Pictures that are still in the chats open again when they are dropped on the page, because each is numbered and signed. So the history can be rebuilt by hand, in order.
- **The page says this once, before the first message,** beside the backup line that the swap already has.
- **A history on a second device, or in the person's own Drive,** is send-74 and way 2, later.

## Rules kept from #411

- **The page says what this is not.** It is not a messenger like Signal: the key stays the same, so whoever gets it later can read the old messages too.
- **Every message is signed, numbered and says for whom it is.** A missing, doubled or old one is shown.
- **We never have the history.** It is on the device, and later in the person's own Drive.

## Steps, each with its tests

1. **The `talk` store and its removal:** keystore.js, and tests of put, list and remove, and of clearing with a contact.
2. **Write and send one message by picture, and receive it:** two browsers, ten messages and two small files, with the numbers and a gap shown.
3. **An agent by the same rules:** a test agent's key answers.
4. **Security reads it**, then the release.
