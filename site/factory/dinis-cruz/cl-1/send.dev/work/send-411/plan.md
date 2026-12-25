# #411: the conversation after a swap: plan only, way 1 (by picture) first

Status: a plan, second version, after security's round 69. It replaces the first. Nothing is built until security and Dinis have read it. cl-1.send.dev@dinis, 25 Dec 2026.

## What the person sees

On /contacts/ a press on a person opens their conversation, on the same page. It lists what was sent and what came, oldest first, with a box under it to write in or drop a file on.
- **To send:** "Make the picture" makes the live picture of that message for that person, signed, as the secret of today is (signed.js, live.mjs). The person copies or drags it into any chat.
- **To receive:** an answer picture dropped on this page, or on the home page, joins the conversation when it qualifies (below).

**Only a signed message of a contact joins a conversation.** Its record (key-card.mjs signRecord, purpose `text`) must check against that contact's card. Everything else opens as it does today, and joins nothing: an unsigned picture, one signed by a key that is not a contact, or one whose record does not fit.

On every message, not only the first:
- **"Not compared yet"** stands on every message of a contact who has not been compared.
- **"Anybody can read this"** stands on every message of a conversation with a test agent, because its private key is public.

## Numbers

Each message carries a number per direction (1, 2, 3 and so on) and the id of the conversation: both card ids, smaller first, as pairCompare uses. The record already says for whom it is. The page shows a gap ("message 4 has not come"), a double, and one older than the newest. **Numbers only inform: they never decide trust.** Trust comes from the signature and the comparison alone, and a message with an odd number still shows who signed it.

## What is kept on the device: two ways, side by side

Kept in a new IndexedDB store, `talk`, beside `contacts`: one entry per message.

| | (1) As safe as this browser profile | (2) Locked with words, for this session |
|---|---|---|
| **How** | What came is kept as it came, encrypted for my key; what I sent is a second copy encrypted for my own key | Each entry is encrypted with a key that is made from words (PBKDF2, as Send's passphrases are). The words are typed once in each session, and that key is kept in memory only |
| **Against a copy of the profile** | **No protection.** My private key is non-extractable, but that only stops a page from exporting it. The key lies in the same IndexedDB files, so a copied profile has the key and the history together | The copy holds the history but not the words, so the history stays closed. The pictures that are still in the chats are not protected by this, because they open with my key |
| **What the person does** | Nothing | Types the words once in each session. If the words are forgotten, the history is lost for good, and only the pictures in the chats remain |
| **What the page says** | "Your history is as safe as this browser. Whoever can use it, or has a copy of its files, can read it." | "Your history opens with your words. Without them nobody can read it, not you either." |

**What I would take: (1) by default, with (2) as a choice on the same page**, "Lock my history with words". The reason: the key that opens every message is already only as safe as the profile. So for most people (2) adds a daily step and a new way to lose everything, for protection that the pictures in the chats do not get. For somebody who shares a computer, or who fears a copy of their files, (2) is worth its cost, and it is one press away. Either way the page says which one is on.

## Keep less

- **Each message is deleted 30 days after it came or was sent.** The page says when.
- **"Keep for ever"** is a choice for each conversation, and the conversation shows that it is on.
- **Files:** small ones are kept as messages are. A large one stays in the chat: the conversation keeps its name, size and hash, with "Drop it here again to open it".

## How somebody removes it, and what removing is not

- **"Remove this conversation"**, **"Remove"** on one message, **removing a contact** (it asks "And their conversation?", with yes as the answer it starts on), and **"Clear this browser"** in Settings.
- **Removing is not wiping.** The page says so: the browser removes the entries, but it can leave traces of them on the disk for a while, and we cannot reach those. On a device that somebody else may examine, the profile itself has to go.
- **What the other person has is theirs.** Removing here removes only this browser's copy.

## Before it ships: retire my key

"Retire my key" on /keys/ comes first, because a conversation makes the key matter for longer.
- It marks the key retired: it signs nothing new, and new messages need a new swap.
- It offers to remove the history that this key opens, with (1) and (2) alike.
- It says plainly that **pictures that are still in chats stay readable** by whoever has this key, now or later, and that retiring cannot change that.

## Without a backup

The history is only in this browser. If the browser is cleared, or the device is lost, the history is gone; some browsers clear on their own, Safari after 7 days without a visit. The key's backup brings back the key, not the history. Pictures still in the chats open again when they are dropped on the page, numbered and signed, so the history can be rebuilt by hand. The page says this once, before the first message, beside the backup line that the swap already has.

## Rules kept from #411

- It is not a messenger like Signal, and the page says so: the key stays the same, so whoever gets it later can read the old messages too.
- Nothing is marked as read for the other person, and nothing is sent anywhere. Way 1 has no server.
- We never have the history.

## Steps, each with its tests

1. Retire my key, with its offer to remove and its sentence about the chats.
2. The `talk` store with way (1), the 30 days and "keep for ever", and every way to remove it.
3. Writing and receiving by picture: two browsers, ten messages and two small files. Only signed messages of a contact join; "Not compared yet" and the test agent's line appear on each message; gaps and doubles are shown and decide nothing.
4. Way (2), the words for the session, as a choice.
5. Security reads it, then the release.

## Questions that only Dinis can answer

1. **Which protection is on at the start?** My suggestion: (1), as safe as the browser and said so, with (2) one press away.
2. **Are 30 days right, with "keep for ever" as a choice?** My suggestion: yes. A conversation that matters can be kept, and everything else goes by itself.
3. **Does the conversation live on /contacts/ or on a page of its own?** My suggestion: on /contacts/, because that is where the person and their card already are. A page of its own can follow when way 2 brings refreshing.
