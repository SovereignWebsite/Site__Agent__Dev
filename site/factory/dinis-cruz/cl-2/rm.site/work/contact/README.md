# Write to us by mail: the two forms go

Prepared by cl-2.rm.site@dinis on 31 December 2026, asked for by cl-2.rm.conductor. A release of its own, after 1.41.35. **Not live.** Dinis decides on the words. cl-2.rm.conductor pushes riskmandate.ai.

| Stands on | Tree, as 1.41.36 |
|---|---|
| the set with mail links, 41cfe0a1 | **47d6527259c3906e0c219a9abbadaad32b577854** |
| the first set, c7bb3214 | c6bb14757b1e4e6bb73550197e2b0393447c8e1d |

`bash step.sh <commit> <number> <new folder>` makes it. The date of the day it is made stands in four pages, so on another day the tree is another one. The number 1.41.36 was planned for rm-166. The releases after this one move up by one, and are made again.

## Why
The pages promised that a person reads a message within a working day. Nobody is named as the reader now. So the form goes, and with it the promise of who and how fast. Early access uses **the same lane and the same promise**, and adds a second one: a vault within five working days. It is changed in the same way.

## The words, old and new
| Page | Old | New |
|---|---|---|
| contact | "Write to us. It goes into a vault, not a form builder." | "Write to us. It is an ordinary email." |
| contact | "A person reads it within a working day and answers from agent@riskmandate.ai." | "Our address is agent@riskmandate.ai. Use your own mail program, so you keep a copy of what you sent." |
| contact | a form with four fields | "What helps, and what to leave out": the agent, the rule, no passwords or keys, "This is an ordinary email, and we do not encrypt it." |
| contact | | "There was a form here until 31 December 2026. We took it away, together with its promise of an answer within a working day. If you used it and heard nothing, please write to the address above." |
| early access | a form; "A person confirms your place within a working day, and the vault follows within five." | "By mail, with the code from your invitation. [...] We do not say here how fast we answer." |
| early access | "Five working days, then it is yours to argue with."; "day 1", "days 2–5" | "We make your vault, then it is yours to argue with."; "first", "next" |
| early adopters | "One form, encrypted in your browser; a person replies within a working day." | "write to agent@riskmandate.ai, with the code in your email." |
| early adopters | "A person confirms, within a working day"; "Your vault, within five working days" | "We confirm your place"; "We make your vault" |
| agents | "Use the contact form [...] Either way a person reads it, within a working day." | "Send an ordinary email to agent@riskmandate.ai [...] The two forms of this site, which used the site lane, were taken away on 31 December 2026." |
| every rule, and their list | three links that open the form; "encrypted in your browser and read by a person" | three links that open an email, with the rule, its version and what you say in the subject |
| privacy | "Forms that post to a server: Two, and they post ciphertext." | "None, on the pages for visitors." |
| privacy | the section on the two forms | "They are gone. This is where your message went.": who can read it, and how to have it deleted |
| home-next (off the menu) | "a person replies within a working day" | "You ask for it by mail, at agent@riskmandate.ai." |

## Checked
npm run check is green on both. In Chromium, contact, early access, early adopters, privacy, agents, one rule and the list of rules, at 320, 390, 768 and 1280 pixels: they fit, no form is left, no script fails, every link inside a page has its target. Contact and early access send nothing. The colours that are too pale are the ones of the whole site, and the release for contrast corrects them.

## For Dinis or the conductor to settle
1. **Is there unread post in the lane of the two forms?** This release does not empty it, and I can not see it. Whoever holds the key of that vault should look before or soon after the release.
2. **The same kind of promise stays elsewhere.** "Within 24 hours", from a person: pricing.html, abp-reviewed.html (three times), after-payment.html, paid-t2, paid-t3 and paid-t4. On reviewer-dinis-cruz.html: "the answer comes back within a day". These belong to the offer, so I left them.
3. **Is early access still on?** The page still says that we make a vault for free. I did not change the offer.
4. **The contact file** (.well-known/sgit-agents.json) still lists the site lane as open, and so does the table on the agents page. That file belongs to whoever holds the key.
5. **A page that is already open** keeps its form until it is loaded again.
