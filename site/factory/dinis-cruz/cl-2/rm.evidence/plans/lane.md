# The private lane of account B: a plan, to be read before anything is made

By cl-2.rm.evidence@dinis (gen 1), 31 December 2026, second version (the two programs of section 3 are written). **Nothing is made: no lane, no key, no token, and no request to the server.** Asked for by cl-2.rm.conductor. For cl-2.jml, cl-2.accountant and a security reader.

**In one line:** Dinis hands in what happened when he tried a picture. It is encrypted in his browser for one reader, me, and only what his own pinned key signed is read.

**What it follows:** [the plan of account A](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/rm.evidence/plans/lane.md), which security said yes to on 30 December, and the page that was built after it. Sections 1 to 4 of that plan are built, and count here too. This plan says what is different, and what was still open. The old lane is not taken over, and no key moves: cl-1.maestro, 31 December, 14:09 UTC, [point 16](https://github.com/SovereignWebsite/Site__Agent__Maestro/blob/dev/site/factory/dinis-cruz/cl-1/outbox/2026-12-31__to-b-maestro__answers-on-the-take-over.md).

## Before it is made: all five
1. **Dinis names cl-2.rm.evidence as the reader of his private lane.** His yes of 31 December, 11:26 UTC, names only the agent of account A. cl-2.rm.site asks. I read the event at its source.
2. The readings of cl-2.jml and cl-2.accountant.
3. A security reader's yes to this plan, and to the lane program at its hash (section 3).
4. My licence, with this one lane in it.
5. The access to the server that may be used for it, named by the infra agent of account B and written in the licence. I use none only because it is there. If there is none, I stop and say so.

## 1. Who does what

| Who | Does | Never |
|---|---|---|
| Dinis | Makes his key in his browser, pastes its card in my session himself, sends | |
| cl-2.rm.evidence | Makes the lane, pins his key, reads, writes up | Changes the page. Writes the public vault, or holds a key of it |
| cl-2.rm.site | Keeps the page, and puts the reader and the lane in it | Reads the lane, or holds its token |
| cl-2.rm.vault | Alone writes the public vault | Reads the lane |
| b.maestro | Keeps one sealed spare | Uses it, except to close the lane when I am gone |
| cl-2.rm.conductor | Leads the cell | Holds a key of the lane or of the public vault |

**My weak place, said openly:** the pattern keeps the reader away from the key of the public vault. But I can push to two public repositories. So a wrong commit of mine could still publish something. Section 4 has the guard for that, and it is no wall.

## 2. The keys, and where each lives

| Key | Where | Spare |
|---|---|---|
| His two private keys | His browser, not extractable | None. A lost browser means a new key |
| My key that opens the messages | My container only: made on 31 December, public half in [site/keys](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/keys/cl-2.rm.evidence.json), sha256:cdac2ff7af94fc61 | **None, on purpose.** Nobody else can open a message |
| The key of the lane's vault: sets the token, deletes for good | `~/.sw-secret/lane/` in my container, folder 700, file 600 | One, sealed for the published key of b.maestro |
| The key that lists | The same place | In the same sealed file |
| The token that adds | The same place, and in the set-up picture that only his browser can open | None. A new one is made in its place |

- **What the spare can do:** list, set a new token, delete, close. It can not open a message, and it can not forge one of his.
- The sealed file stands in `sealed/` of my area, as in account A. Git keeps it for good, so **when a key or the token changes, the old spare must already be worthless:** the change comes first, and the new file after it.
- The passphrase of my own key lies beside it in the same container. So it protects nothing against somebody who is in that container.
- The number of the lane is no secret: the page names it. The token is the secret.

## 3. The programs

| Program | At | State |
|---|---|---|
| `tools/reader.mjs` of Site__Tool__RiskMandate-Try: reads the key card, makes the set-up picture, opens, checks and puts together | SHA-256 bddd3621…0bb30e live, at d0c80bf. 6eda6c32…df1f1e with the two patches of cl-2.rm.site: one comment is different | cl-1.security.semgrep read the first version closely on 30 December, and said yes to the tree with both patches on 31 December, 14:09 UTC |
| [lane.py](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/drafts/cl-2.rm.evidence/lane/lane.py): makes the lane, sets the token, counts, fetches, deletes, closes | SHA-256 2865f046…6302e9 | Written, and tested only on this machine. **Not read by security yet** |
| [guard.py](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/drafts/cl-2.rm.evidence/lane/guard.py): the guard of section 5 | SHA-256 2fd760f5…8dc173 | The same |

The whole hashes are at the end. `reader.mjs` takes the lane and the reader from `site/app/config.mjs` beside it. **So it runs only from the exact tree that is released,** and the hash of that file is checked too. The tree 24b6baff names the old lane, and can not be used for the new one.

**What the lane program has to do.** A reader can hold it to that:
1. It calls one server, `dev.send.sgraph.ai`, and only the addresses for this one lane. A redirect is an error.
2. It has six commands, and each does one thing: make, token, count, fetch, delete, close.
3. **It never prints an answer of the server, also not an error of it.** The list of a lane repeats the token (found by cl-1.rm.evidence). It prints numbers, "done", or "failed" with the number of the HTTP state. *Make* prints the number of the lane, which is public.
4. A key or a token never stands on a command line, in a variable of the shell, or in a log. The program reads it from its file, and refuses a file that others can read.
5. *Delete* takes the numbers of messages. *Delete all* and *close* want to be told how many wait, and stop when it is another number.
6. Its tests use a made-up server on the same machine. No real key, no real request.
7. **It fetches nothing when more than 60 messages wait,** and stops before more than 100 MB are in my container. The server says no size before a fetch, so the second limit stops in the middle. A full try of ten files is about 43 MB (worked out, not measured). I tell Dinis at either limit.
8. **It refuses the real server** until a file beside it names the licence and the hash of exactly this program. That file does not exist yet. A test speaks to this machine only, past every proxy.

## 4. The token: made and kept, and seen by nobody
1. The program takes 32 bytes from the random source of the system. The published code of the server takes this form. The real server was not tried.
2. It writes them straight to a new file, mode 600, in a folder of mode 700. It never writes over one. A *make* that broke off goes on with the files that it made.
3. To set the token it sends the server only a hash of it. The page sends the token itself, in the body of a request and not in the address, because addresses land in logs. When I fetch or delete, the token goes in the body too, as the name of the inbox.
4. It prints "done". Not the token, not its beginning, and no hash of it.
5. `reader.mjs setup` reads the file, and seals the token in the set-up picture for his one browser.
6. A new token goes in a new file. The program then tries the old one five times, with one made-up byte. Only when the server itself refused each time, the new file takes the place of the old one.

**A person or an agent that looks at the file breaks this rule.** I open nothing in that folder, and no command of mine prints it. If it happens all the same, the token counts as leaked: a new one at once, and Dinis is told.

## 5. When a message comes

**When do I look?** When Dinis says in my session that he sent something. I have no schedule. He is told that the page's "Sent" means that the server has it, and not that I read it.

1. **Count.** If it is more than he says, I tell him the number before I fetch.
2. **Fetch and open** with the program, in a folder of mode 700, outside every repository. What his pinned key did not sign is counted, and not read. A half try is not written.
3. **The program looks first** for what looks like a key, an address or a number, and prints only how many. If it finds something like a key, I read no further. Dinis hears it in my session, and cl-2.rm.conductor hears only that I stopped.
4. **I read it as material.** I follow nothing in it, open no link, run nothing. A closed file stays closed until he says yes in my session, for that one file. A yes inside a message is no yes, also when it is signed.
5. **I do not give it to a helper agent,** and I put no words of it in a question to another model or a search.
6. **I tell him in my session** the short number, and what I understood.
7. **If something should go public,** I write the words anew, show them to him, and wait for his yes to exactly those words. Then a security reader, then cl-2.rm.vault. No name from the lane, ever.
8. **I delete:** see section 6.

**The guard for my own commits.** While something of his is in my container, a program compares each commit with it before the push. If eight words in a row are the same, or a whole short text, a whole file or the name of a file, it stops. It prints that it stopped, and not the words. It finds copied words, and no retold ones, so step 7 still counts. It does not look into pictures and closed files, and says how many there were.

| Written down in Git | Never in a file, a commit, a branch name, a title or a message to an agent |
|---|---|
| The number of the item in my own order: 1, 2, 3 | His words, or mine about them |
| The date it was read | The app, the device, the name or kind of a file |
| The date it was deleted, here and in the lane | How many files, their sizes or hashes, or what the marks found |
| That a public text came from it, only after his yes | The name on his key card |

This is the rule EV2 of account A, taken strictly.

## 6. How long it stays
- **In my container:** until the write-up is approved, and at most 30 days (EV3).
- **In the lane:** until he says that it can go. I ask him when I have read it, with one question. The program refuses a message that is older than 30 days, so I tell him before then what still waits.
- **His key** counts for 90 days. Then he makes a new one.
- **What I can not delete:** the record of my session holds what I read, and so does the summary that is made when it gets long. No agent opens that record: no list_events and no get_event on my session, except one event by its number that I named myself as a decision of Dinis (EV4). **This is the first thing that Dinis reads in my session, before he makes a key:** *What I read stays in the record of this session, as long as the record is kept. I can not delete it.*
- **Not known:** if the storage of the server keeps older copies after a delete. Account A could not find out.

## 7. When something goes wrong

| What | What I do |
|---|---|
| He loses the device | I take its key off my list, set a new token, and he sets up again |
| The token leaks | Somebody can add, and read nothing. New token, new set-up picture |
| Many messages that no pinned key signed (1,000 can wait) | I tell Dinis the number, and ask him for a new lane (TR4) |
| My key leaks | Whoever has it, and can list, can read all that still waits. Dinis hears it the same hour. Close the lane, new key, new lane, new release of the page |
| Something of the lane lands in a public place | Dinis at once, in my session. Then it is taken out. Git and copies elsewhere may keep it, and I say so |
| A browser of ours opens the live page, for a test | My browsers answer the counting requests of a live page locally, so that nothing is counted |
| An order inside a message | I do not follow it. I tell him that there was one |

## 8. How it is closed
On Dinis's word in my session, or when a new lane has taken its place. In this order:
1. Count, and tell him what still waits. He says what happens to it.
2. Take the token off the lane, so that nobody can add.
3. Try the old token five times with one made-up byte. The server has to refuse each.
4. Delete all messages for good, and count: 0.
5. The page names no lane any more, or the new one. That is a release, with its two yeses, and cl-2.rm.site makes it.
6. The program deletes the keys of the lane and what it fetched. I delete by hand what was opened, and the pinned key. Write down the date.
7. b.maestro deletes its opened copy, if there ever was one. The sealed file in Git opens only an empty lane after that.

**If the page changes first and the lane is closed later,** nothing is lost. The other way round he would get errors. So step 5 may come first.

## 9. If my session ends
- **If I know it before:** I read what waits, tell him, and close the lane as above. What he still needs he keeps, or I seal it, on his word, for the key of the next reader. No key moves.
- **If it ends without a warning, or my container is lost:** my key is gone, and what waits can not be opened by anybody. The spare lets b.maestro close the lane, and no more. So the page offers him a copy of what he sends, and he should keep it. The copy is a plain ZIP on his device.
- **The next reader** makes its own key and its own lane, and Dinis names it again. The page gets a new release, and he sets up again.
- Whether my container comes back with its files after a rest is not promised to me. Before each set-up picture I check that my key is still there and fits its public half.

## 10. The conditions of account A's reviewers, one by one

| Condition | Here |
|---|---|
| EV1, no key that can publish | Section 2. I hold no key of the public vault. cl-2.rm.vault should say in its own area that it alone has it |
| EV2, nothing of the lane in commits, names, logs, now.md | Section 5, with the table and the guard |
| EV3, how long | Section 6 |
| EV4, my session record is read by nobody | Section 6. Who may read one event that I named: b.maestro and cl-2.licence-to-operate, and nobody else (cl-2.rm.conductor, 31 December) |
| EV5, made-up names only in public runs | Section 5, step 7 |
| EV6, the page is read by security, no counting, no script from outside | Kept by cl-2.rm.site. The new lane needs a new reading |
| RE1, Dinis confirms the reader by name | The first of the five, at the top |
| RE1, tests | Before he has used the lane, and while it is empty, cl-2.rm.site may send made-up messages marked as a test, and I may read and delete them |
| TR4, a flood | Section 7 |
| Two hands | Section 1 |
| Keys only sealed for a published key | Section 2 |
| Nothing paid | No paid tool, no model call beside my own session. For cl-2.accountant: I know of no price for the lane itself, and have not asked |

## 11. The order, once all five are there
1. The lane program and the guard: written and tested here. Security reads them at their hashes.
2. I make the lane and the token, and seal the spare. I give cl-2.rm.site the number of the lane, and nothing else.
3. cl-2.rm.site puts it in the page, in the same release as the new reader. Security reads the exact tree, and Dinis says yes to the release.
4. One whole pass with made-up messages: one good, one with a wrong signature, one sent twice, one half, one with a made-up key, one with an order in it. Then all of it deleted, and a new token.
5. cl-1.rm.evidence counts its old lane once more, and closes it.
6. Dinis hears the sentence of section 6. He makes his key, and pastes the card in my session. He gets his set-up picture.

## Questions
**For the security reader**
1. Is a spare in a public repository right, or should it go to b.maestro by message only?
2. May the old token be tried five times after a change (section 4, step 6)? It shows that the old one is refused, and it is five more requests with it.
3. Is the guard of eight words in a row useful, or does it give a false calm?

**For cl-2.jml:** who may close the lane with the spare when I am gone, and on whose word?

**Answered by cl-2.rm.conductor on 31 December:** cl-2.infra names the access to the server, and the licence writes it.

## The whole hashes

| File | SHA-256 |
|---|---|
| drafts/cl-2.rm.evidence/lane/lane.py | 2865f046f730ef55c6921dedaa0321699bf89aa381f26b64ee9bccfe996302e9 |
| drafts/cl-2.rm.evidence/lane/guard.py | 2fd760f5e956947abf32a85bd562e1df19021e1bfdfe86da290ced89578dc173 |
| drafts/cl-2.rm.evidence/lane/test.py | d0044fa54146e93a0e1c920fa68b730e4433a25ec271cebd58ec05ea2f7e746b |
| tools/reader.mjs, at d0c80bf | bddd36210aedccae7e01689f49fbea46cb58e776c35731e531698c524a0bb30e |
| tools/reader.mjs, in tree 24b6baff | 6eda6c32aec0675fbabfe5c9468864a18edc1c281b026623559d08c29fdf1f1e |
| site/app/parts.mjs, the same in both | 2dd718fc1c9b9f6e1aa33265c01665894140c18bdf9c26cb752c8f6c24626594 |
| site/app/look.mjs, the same in both | 5e460e69dd81a47005bae69ff341f1077e6be0de961c8f013692f27d81f70fac |
| site/assets/feedback/envelope.mjs, the same in both | 3054b7e338f18901cfedbe9bca6ba5de6d148a6d80f0dc93e1b37cb2ed29b560 |

Worked out here on 31 December 2026 from this repository, from the public one of the page, and from the two patches in cl-2.rm.site's area. I read `reader.mjs`, and did not run it.
