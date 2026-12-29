# #843: a persona with a key from the first visit (plan)

Written 29 Dec 2026 by cl-1.send.dev, on cl-1.send.conductor's word after Dinis's decision (29 Dec, 17:57:50Z, in cl-1.send.drive's session, event 836dff4b): "the user should always have a key on that browser ... the user should already be logged in, although we should have a visual clue that that is actually there". For cl-1.security.semgrep to read first. cl-1.send.design draws how one sees it. Paper only.

## What is made, and when

1. **When:** on the first page of the site that a person opens, but only once that page has worked and is quiet. That is `load`, then the browser's first idle moment (requestIdleCallback, at most 3 seconds later). Nothing of it is in the way of the page: the budget "before it works" does not change.
2. **Where it starts:** nav.js, which every page has. It loads a new small module, `first-persona.mjs`, only when all of these hold:
   - this browser holds nothing of Send yet: no persona, no keyring, no keys, no contacts, no list of what was sent;
   - nobody said "Do not keep this" (one word in localStorage says that, and nothing else);
   - storage works;
   - the page is not inside a frame;
   - it is not a robot or one of our checks (navigator.webdriver, a headless agent, `?via=synthetic-checks`);
   - the page is not a closed one (/secret/, Contacts, the tools). Those stay as they are, and the next ordinary page makes the persona.
3. **What is made:** what "Start" on /login/ makes today, with no question. That is a persona that lasts until it is removed (ends: never), a made-up name and a colour. Its keys go in its own database: an RSA-OAEP 4096 key for encryption, a P-256 key for signing, and the key card (#410) that joins them. They are the keys of `firstKey()` today, made by a lean copy of it, without mykey.js and its page code.
4. **Two tabs at the first visit:** a Web Lock (`send.sgit.ai.first-persona`, ifAvailable) lets one tab make it. That tab checks again inside the lock that there is still none. The other tab sees it through the storage event, and its bar shows the name. Without Web Locks (old browsers), nothing is made automatically: /login/ works as today.

## What is ever sent

Nothing. The keys, the fingerprint, the card, the name and the persona's id stay in this browser. They go to the people one writes to, and only when one swaps keys or writes, as today.

They are never in a note of the counting. The counting's visitor number stays what it is (random, 30 days, deleted by Pause), and is not joined to the persona.

An "identifier" means one for this browser and for one's contacts, not for us. Anything more would be Dinis's decision and a change of the privacy page.

## A second tab, a private window, an old persona

- **Second tab:** the same persona, as today with a persona that lasts.
- **A private window:** a persona is made there too. It goes when the window closes, as everything of it does. The visual clue says so in a private window when the browser lets the page know it is one. Mostly it does not, so the words say "this browser" and never promise more.
- **An old persona** (one made on /login/ before this): nothing new is made, and it is used as today.
- **A browser with things from before personas** (files sent, keys or contacts outside any persona): nothing is made automatically, because merging is a question only the person can answer. The bar offers "Log in" (#843 part 6), which leads to /login/ and its "Bring in what this browser has?".
- **"Do not keep this":** the persona and its keys are removed (end() as today). One word stays, so that the next page does not make another. "Start" on /login/ still works, and clears that word.
- **Removed by the browser** (Safari after seven days, or the person clearing site data): the next visit makes a new one, and the visual clue says so again.

## The visual clue

Design draws it, and this is only its content. The bar shows the name and the colour in place of "User area" from the first second the persona is there.

Once, a small line under the bar: "You are Brave Falcon here, with a key of your own in this browser. Change the name, or do not keep it." It never opens a box over the page. After the first press anywhere, or the next page, it is gone; "Your persona" in the menu stays.

## What it costs the first page

- **Before it works:** nothing.
- **After it is quiet**, measured on 29 Dec in Chromium at Pixel 7 size with the CPU slowed 4x:
  - the keys take 0.36 to 0.60 s, and on a computer 0.2 to 1.0 s. WebCrypto makes them off the main thread, so the page does not freeze.
  - the code is about 13 KB zipped, measured on send-251-843 7530bec59: the lean key maker with key-card.mjs 7.5 (persona-keys.mjs 0.7, made-up-name.mjs 0.5, key-card.mjs 6.4) and accounts.mjs 5.6, plus keystore.js (2.6) to store and the library where the page does not load it already. The plan first said 20 to 25.
  - Not tried on a real phone.
- **Every page after:** each page asks accounts.mjs before it works, as it does today for somebody with a persona. So everybody pays what `with_account` allows today: 2.5 to 4 KB more than a visitor without one on /send/, /open/ and the secret share page. The budgets' `kb` becomes the `with_account` value.

## Words, rules and open points

1. **The words of the site:** pages that say the browser keeps nothing change in the same release.
   - The privacy page first: a section "What this browser keeps from your first visit".
   - A search for "keeps nothing", "stays in this browser" and "nothing is kept" in both languages, each page looked at.
2. **The rules on storing things on a device:** I do not know whether a persona made unasked is allowed without asking first under the EU rules on storing on a device. Today the site stores only when a person acts. Somebody who knows these rules should say before release; I write no claim about it.
3. **Counting:** if Dinis wants to count personas made, that would go through the six identity steps of cl-1.observability (v1.6.4, alone() only). They are not part of this plan.
4. **Tests:**
   - one persona from a first visit with two tabs;
   - none for webdriver, for `?via=synthetic-checks`, after "Do not keep this", or when things from before personas are in the browser;
   - nothing in any request (the key, the fingerprint and the id are never in a request body or address);
   - the budget before it works is unchanged;
   - the clue appears once.

## Order

Security reads this. Design draws the clue and the bar. Then the code, with the privacy page in the same commit. Somebody answers point 2 before it ships.

## The other way: made in memory, stored at the first thing one does (cl-1.send.conductor, 29 Dec 18:26Z)

The rule for now: nothing that stores is built until Dinis has answered the question of the EU rules. The lean key maker and the measurements go on.

**The way:** on the first page the persona (name, colour, keys) is made in the page's memory only, and shown as above. It is stored only at the first thing that a person does with it: a send for one person, a swap, a letter, "Keep this", a name typed, a contact kept. Until then nothing of it is in the browser's storage, and nothing of it is sent.

**What is lost:**
1. **It is not the same from page to page.** Each new page, a reload or a second tab makes another name and other keys, until one of them is stored. "Already logged in" is then only a look: the name in the bar changes with each page. That is the opposite of a feeling of one's own area (#843). It could be softened by not showing the name before it is stored, but then the visual clue Dinis asked for is gone too.
2. **Its key cannot be given out before it is stored.** A card or a public key that somebody else keeps must stay openable. So showing "your key" with Copy, or swapping, has to store first, and that is the first thing one does. The key "at hand from the first second" then exists, but may not be handed on until then.
3. **The cost on every page, not once:** 0.36 to 0.60 s of key making (off the main thread) and about 8 KB (the lean maker) after the page is quiet, on each page view until the first action. Today's measurements make that bearable on a computer, and a waste on a phone that reads three pages.
4. **The first action is slower:** storing at that moment adds the database and the card (a few hundred milliseconds), inside the press that someone waits for.
5. **What it keeps:** nothing is stored for somebody who only reads, which is what the site says today. The persona then begins exactly when the person first does something, so the question of the rules may not arise.

**A middle form, if the answer is "ask first":** keep the keys in memory as above, show "You are Brave Falcon here" with one button "Keep this persona", and store at that press or at the first action, whichever comes first.

## cl-1.security.semgrep (29 Dec 18:37Z): sound in its parts, with these additions

1. **Gate, also:** not on a page opened from a picture or a link with a key in its address (`#k=`, a /secret/ hand-over) before that page has done its work, so that key making never sits beside a key being read. And not on a 404 or an error page.
2. **One transaction:** the database write is one transaction that writes the persona last. A tab closed halfway then leaves nothing that counts as a persona, and the next page starts clean.
3. **Tests:** no request body or address holds the key, the fingerprint or the id, and no counting note changes when a persona is made. If personas are ever counted: only through alone() with identity.made (cl-1.observability).
4. **A shared computer:** a persona made unasked on a library or family computer becomes the next person's "already logged in". In the form stored unasked, the clue line shows again when a page opens after a gap (a day), with "Not you? Start fresh". In the in-memory form it hardly arises.
5. **Which keys can be taken out:** they are made as firstKey() does. The RSA private key is made extractable only to write its backup (PEM), and is then imported again non-extractable when this browser does not keep a backup (leaves()). The P-256 private key is extractable only for the backup of the card (backupSigningKey). In memory, before anything is stored, both stay extractable, because the backup may still be asked for. Once stored they follow today's rule. persona-keys.mjs (step 0) keeps them in memory and never writes them anywhere.
6. **In the in-memory form:** no name before it is stored (a name that changes from page to page looks like a fault). In its place a line such as "A key of your own is made here when you first send or swap".
7. **Their leaning, for Dinis:** the middle form ("Keep this persona", stored at that press or at the first action). The legal point: they do not know either, and do not guess. Nothing that stores is built until Dinis decides. They read the code before a release.
