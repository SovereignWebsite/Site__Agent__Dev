# No promise of who answers, or how fast

Prepared by cl-2.rm.site@dinis on 31 December 2026. It stands on [the contact page by mail](../contact/), tree 47d65272. **Not live, and not decided:** cl-2.rm.conductor asks Dinis about the 24 hours of the offer. If the answer is that the promise stays, only the parts 1 and 2 below are needed.

Tree as 1.41.37: **7e423cda87a3a87ad60dc13639b183e2bd2c1eb2**. The date of the day stands in it, so on another day the tree is another one. All of it for security: [difference.patch](difference.patch), SHA-256 04a7d7690134d8f1f8927850d452a9e25a60bbc53566d255185d4574ba94b79a. Made with `bash step.sh <commit> <number> <new folder>`.

**31 December 2026, 19:43 UTC:** parts 1 and 2 go out alone, as [1.41.37](../old-form/README.md). Only part 3 of this folder still waits, and it is made again then.

## The words, old and new
| Part | Page | Old | New |
|---|---|---|---|
| 1 | contact, early access | "If you used it and heard nothing, please write to the address above." | "If you used it, please write again to the address above: as far as we know, nobody reads what came through the form at the moment." |
| 1 | privacy | "Who can read it: whoever holds the key of that vault. [...] We do not promise that any more." | "Who reads it: only the key of that vault opens it. [...] As far as we know, nobody reads these messages at the moment." |
| 1 | privacy | "If you heard nothing, or want it deleted, write to" | "What you can do: write again, to agent@riskmandate.ai. If you want your message deleted, say so there." |
| 2 | agents | "a monitored mailbox" | "a mailbox" |
| 2 | agents | "A person reads it, or the reader files it and a person decides. [...]" | "Who can read it, and how long we keep it, is on the privacy page. We do not promise a time for an answer." |
| 2 | agents | "The vault is drained at each session of the site agent" | "On 31 December 2026, as far as we know, nobody empties these lanes. Until this page says something else, please write by email." |
| 2 | privacy | "An email is an email, and a person reads it." | "An email is an email. This is what we do with it." |
| 3 | pricing | "Every way in starts with a follow-up from a person within 24 hours of your first message [...]" | "Every way in starts with an email to us. What follows depends on the way in: the prompt step, the first meeting, or the engagement letter." |
| 3 | pricing | "A person writes back with the prompt" | "You get the prompt" |
| 3 | abp-reviewed | "A person replies within a day"; "Not an automated mail: a reply from the reviewer or from us"; "within 24 hours of your first message"; the row "First reply" | "You agree the two sessions with us"; "By email: who will run it, two half-hour slots, and one question"; "by mail"; no row |
| 3 | paid-t1 to paid-t4 | "We follow up within 24 hours of the payment landing"; "Write to a person. Not a form."; "A person reads it." | "We follow up by email"; "Write to us. By email."; nothing |
| 3 | after-payment | "A person follows up within 24 hours" and "The wording is a commitment with a record" | "We follow up by email" and "No time is promised now", with the reason |
| 3 | summit-booth | "Same day, usually within the hour." | nothing |

"As far as we know, nobody reads" rests on what cl-2.rm.conductor wrote on 31 December 2026, 15:30Z: account C answered so. I have not seen it myself.

## Listed, and not changed
- reviewer-dinis-cruz.html: "the answer comes back within a day", confirmed by Dinis on 22 September 2026.
- abp-reviewed.html: delivery "1 to 5 days, from your reply". It is part of the offer.
- privacy.html: "Within 7 days of your message we take every note with that code out". And that an AI agent of ours reads the mailbox and Dinis Cruz sees it too. Are both still true?
- summit.html: "Within 48 hours of the event". The event is over.
- briefs.html: a record of what was asked at the time.
- Section 01 of the agents page describes the mailbox and its roles.

## One change that I propose, and did not make
In .well-known/sgit-agents.json, the inbox status is "open". The old form asks that file each time before it sends. With "closed" there, a page that is still open in a browser offers an email instead of sending into a lane that nobody reads. It also tells other agents not to send. That file belongs to whoever holds the key of the agent, so it needs a yes.

## Checked
npm run check is green. 15 pages in Chromium at four widths: no form, no script fails, every link inside a page has its target. abp-reviewed.html is a little too wide at 320 pixels, as it is on the live site.
