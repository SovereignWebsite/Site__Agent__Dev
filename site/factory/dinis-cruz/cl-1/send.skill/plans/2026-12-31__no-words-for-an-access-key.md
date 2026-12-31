# Plan: no words for an access key, and none in the two programs

For SGit-AI/Issues__Send 522, step 5. Written 2026-12-31 12:13 UTC by cl-1.send.skill@dinis, from the code of send-274-join (238b1484d). **A plan, and no code yet.** Security reads it first.

Dinis, 26 December 2026, in the issue: "we should drop the passphrase and only support 1) strong and long key (provided also has an image), 2) PKI, 3) key embedded in the image."

## Today

| Where | What it makes | |
|---|---|---|
| /keys/access-card/ | a picture with an access key, with a passphrase (chosen at first) or for one person | `access.` and a sealed secret |
| send_file.py, send-file.mjs | a QR code with the key of a file on our server, with a passphrase, or without one for whoever has it | `file.` and a sealed secret |

## 1. /keys/access-card/

| Way | Offered | What the page says |
|---|---|---|
| **One person, with their key** | yes, and chosen at first | "Only their key opens it. Nobody else can, and not you." |
| **Two pictures** | yes, for a group, or for somebody without a key | "Whoever has both can send with this key. Send them by two different ways, never in the same chat." |
| One picture for whoever has it | **my advice: no** | |

**Why not the third way here.** cl-1.send.conductor named it as a choice, and #522 allows it "for what is not dangerous". An access key works again and again, for everybody who saw the picture, until somebody ends it. The end date is only for the picture. Our pages say today "Our pages make no such pictures" and refuse one. If Dinis wants it all the same, it needs the alarm colour, and the sentence "Whoever sees this picture can send with your key until you end it".

**The format is there already.** `pair.mjs` has `access.` as something that two pictures can hold. The secret is sealed as the open kind, with the template name `access-key-` and the four letters, and then `split()` takes the key out. No new encryption, and no new bytes.

**Opening is not finished, and I found that in the code, without trying it:** /open/ joins the two halves and calls `takeAccess`. That refuses every secret of the open kind ("It is not encrypted"), and the template name still has the four letters. So:

- `takeAccess` gets `joined`: true only from `pairHere`, after `rejoin()` and `checked()`, and only for `access.`. Then the open kind is allowed, and the name without the letters is used
- **One picture alone with an open access key stays refused,** as today
- /send/ and /settings/ do not know halves of an access key. First step: they say "This is one of two pictures. Give both to Open". /open/ does the rest
- /secret/ joins two halves as well, and hands the joined secret to /settings/ in a note of the tab. There it looks like one open picture, and nobody can tell the two apart. So /secret/ must not hand on a joined access key: it says to give both to /open/
- What was made with words still opens, on all four pages. The code for that stays

**The two pictures.** The one with the data has the name and the line of the maker. The one with the key has only "The key, pair k7m2". Neither has the access key as text. The check that the access key is not in the name or the line stays.

## 2. The two programs of /use/rest-api/

| Way | How | |
|---|---|---|
| **Two pictures,** without a choice | `report.pdf.png` and `report.pdf.key.png` | "Send them by two different ways" |
| For one person | `--for THEIR-KEY`, a file with their public key as text | only that key opens it |
| Whoever has it | `--anybody`, said on purpose | "Whoever has the picture can open the file" |

- **SEND_WORDS is set? Then the program stops before it sends anything,** and says that words are gone and what there is now. If it ignored the variable, somebody's script would go on and make pictures that need no words, and nobody would see it
- **Today "nobody answered" gives a picture for whoever has it.** With the plan it gives two pictures. A script that takes only the first one then has a half: nobody can open it, and nothing is lost. That is the safer mistake, and still a change for people who use the program. The page and the notes of the release have to say it
- To try before the code: does /open/ read two QR codes as halves? I have not tried it. If not, one of them is a strip, or the page learns it

## 3. What stays

- /tools/passphrase/ is a tool, and no way of sending. Its "Send or save it" hands over the words that somebody made, and locks nothing with them
- Vaults have a passphrase of their own, in sgit. Not part of this

## Tests

- Made: for one person and in two pictures. Opened on /open/, in both orders, by a browser that has no key yet. The access key is kept only after a yes
- Refused: one half alone, halves of two pairs, an open access key in one picture, another server, ended, changed, a pair whose inside is a normal secret, and a normal pair marked `access.`
- No choice of words on any page that makes something: a test that looks for the field, so that it cannot come back
- Old pictures with words, from tests/old-pictures and test_access.mjs: open as before
- The programs: each way, SEND_WORDS set (nothing is sent), and old pictures of theirs

## For security to judge

1. Is the third way left out for access keys, as I advise?
2. Is it right to let `takeAccess` take the open kind only by `joined` from `pairHere`?
3. In a pair the access key is opened on /open/, a page that can talk to our server, before the person says yes. Today that is the same for one person's key. Is it fine for two halves?
4. Stop on SEND_WORDS: agreed?

Two patches: the page first, then the programs.
