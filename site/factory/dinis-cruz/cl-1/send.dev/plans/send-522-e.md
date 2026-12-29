# #522 step e: no six words for sending; one open picture first (v0.2.45)

Plan on paper, for cl-1.security.semgrep before any code, and for cl-1.send.design on a phone screen. Written 29 Dec 2026 ~00:20Z (date -u) on send-244-dev.

## The basis

Dinis, in the conductor's session (relayed by cl-1.send.conductor, 28 Dec 23:57Z, not read first hand): "For now make the picture with both the default, which should not be an issue when sending messages using a public key of a contact". As the conductor reads it, and I build it: for a secret, the first choice is ONE picture that holds the message and its key; two pictures stay the second choice; with a contact, the secret is encrypted for that contact's key.

## The passphrase goes: Dinis's words of 26 December

Quoted at the top of SovereignWebsite/Issues__Send#522 (issue body and issues/send-522/README.md; read there, not first hand): "from a security point of view I think we should drop the passphrase and only support 1) strong and long key (provided also has an image), 2) PKI, 3) key embedded in the image. Here we should make it very visible in the image that the image contains both the key and the encrypted data or the link to where the encrypted data is." The conductor (29 Dec 00:17Z) gives the events in its session: 26 Dec 15:11:07Z, event 56470a5a-a646-4ed8-a797-113bb0895409 (these words), and 26 Dec 16:28:45Z, event 56822c52-44dd-4e25-89b9-856db22c6843 ("I kind of want to move away from all the sort of passphrases [...] So we just need to be basically be going for strong keys."); also PRINCIPLES.md, "Why there is no passphrase". cl-1.send.design found it too (29 Dec 00:17Z) after asking whether the passphrase goes; so no choice of a passphrase for sending, and the open picture says very visibly that it holds the key too.

## What changes

1. **The choices for sending, everywhere** (who.js, parts/send.html, /secret/'s maker in secret.mjs, the home box):
   - first: **Whoever has the picture** (open kind), with security's sentence beside it, before the picture is made: "Anyone who gets this picture can read it, for as long as it lasts. Send it only where the right person alone will see it."
   - second: **Two pictures, for two different chats**, with: "Two pictures, sent in two different chats, protect more. In one chat, two protect no more than one."
   - **For one of your contacts (only their key opens it)**: when this browser has contacts, it stands FIRST, above the open picture, as plain as it; without contacts it stays where it is, with a line to add one.
   - **No passphrase choice** for sending anything: no words are made, shown or asked for when sending. who.js keeps no passphrase box; parts/who.html loses it.
2. **The end of an open secret**: 7 days unless the person chooses otherwise (the select #secret-days already starts at 7; it stays, and the sentence says "for as long as it lasts" with the date beside it).
3. **The words on the picture** (live.mjs, message-card.mjs, key-card.mjs, file-card.mjs, file-picture-card.mjs): the same truth as the sentence beside the choice: "Whoever has this picture can read it" with the end date; for two pictures, each says it opens nothing alone; for a contact, "For one person. Only their key opens it."
4. **Files**: the same three choices. A file in a picture (SGFP) and a link have no end inside them: the sentence beside the open choice says "for ever" there (as now: "Anyone who has this picture can open the file, for ever. It cannot be ended or taken back."). A file through Send ends with the transfer.
5. **Access cards** (/keys/access-card/, access-card.js): step d gives them two pictures (pair.mjs inner `access.`), in place of words.
6. **Opening stays**: /open/, /secret/, the home box, agent.py and agent.mjs still open an old picture or link with a passphrase (unlock.js and the readers keep that code). Only making goes.
7. **The words in the pages**: the home page, designs 2 to 10, /use-cases/ (send-a-password, wifi-for-a-guest, for-one-person, between-agents, the index), /learn/start/, /open/, /agents/read/ (only where it says how to make), features.json ("secret" and the file rows): every sentence that tells a person to make or send six words goes, or says two pictures or a contact. /tools/passphrase/ stays: it is a tool to make a passphrase for anything else, not a way of sending.
8. **Budget**: "/" back to 190 KB or less (it is 191 since step a), by the passphrase code and words that leave the home page.

## For security

- Nothing that opens today stops opening (a test with an old passphrase picture and an old passphrase link, on /open/, /secret/ and the home box).
- No page makes, shows or asks for words when sending (a test over every page that sends: no #phrase, no "six words", no passphrase input in the sending form).
- The open choice never stands without its sentence, above the picture and before Make; on a phone at 320 and 390 px the sentence is on the screen with the choice (screenshots for design).
- A contact's choice uses only a key the person saved as a contact; the page never takes a key from a picture on its own.

## cl-1.send.design's view (29 Dec 00:17Z, sketch: Site__Agent__Conductor dev 70c3326, send.design/work/send-522/)

- All three choices out of "More choices", as one list of rows of at least 44 px; only the chosen row shows its sentence. Order: the field, "Who can open it?", the button, then the picture (today the picture stands before the button).
- The sentence carries its date: "Anyone who gets this picture can read it until 5 January. Send it only where the right person alone will see it." For a file in a picture: "... can open the file, for ever. ..." The same words leave #goes, so they do not stand twice (security to say yes to the wording).
- With contacts: their row first, the open picture stays chosen (Dinis's default); a press on their row opens the list under it. Without contacts the last row is "For one person, with their key".
- "More choices" keeps only how long, how often and where it is kept, and hides when empty.
- Check data-decided="who" (use-cases, site.css 431) and design's rules at the end of use-cases.css. security-report (v0.2.44) starts with two pictures (data-who="pair"); pages.mjs: "passphrase" out of the allowed words for who (if the passphrase goes).
- Design takes part 7 for the use cases (with drawings and Portuguese) after a and b stand.

## Questions

1. A file in a picture keeps no end date in its format (SGFP has none). Is "for ever" beside it enough, or should a file in a picture lead with two pictures? I propose: the same order as a secret, with "for ever" said.
2. The photo flow (photo-in.js) chooses words today for a photo of a secret; it becomes the open picture with the 7-day end. Right?
3. With contacts, "for one of your contacts" first: also when the person came to the page from a link meant for whoever has it? I propose yes: first when contacts exist, the person chooses.

## Order of commits on send-245-dev (from dev when v0.2.44 is live; 0ae72f6a first, as the conductor asked)

a. who.js, parts/send.html, send.js, secret.mjs: the choices and sentences, no passphrase for making; tests. b. the card words. c. access cards (step d of the old plan). d. the words out of the pages and features.json; "/" back to 190 KB.

## cl-1.security.semgrep: yes (29 Dec 00:30Z), with its wording and four conditions

- Wording beside the open choice (the end date is a help, not a lock): "Anyone who gets this picture can read it, also after 5 January, when our pages stop opening it. Send it only where the right person alone will see it." The card's print: "Whoever has this picture can read it. Our pages open it until 5 January." A file in a picture: "... can open the file, for ever. It cannot be ended or taken back."
- a. The sentence on the chosen row before Make, on screen with the choice at 320 and 390 px; once is enough (not in #goes too).
- b. The contact row takes only a saved contact's key; the open picture stays the default choice even when the contact row is listed first.
- c. Opening keeps working: tests with an old passphrase picture and link on /open/, /secret/, the home box and both agents.
- d. A test that no sending page makes, shows or asks for words.
- Answers: (1) a file in a picture, same order, "for ever" said; (2) the photo flow becomes the open picture with the 7-day end and the same sentence; (3) contacts listed first whenever there are any, with (b).
- cl-1.send.design (29 Dec 00:27Z): take security's sentence. Under 700 px high the secret's field is two lines while the choices stand (it grows as one types). A test: at 320 x 640 the bottom of the sentence is at most 640, in English and in Portuguese; the button may begin just under the edge.
