# rm-36: the words of the privacy page

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-36: The words of the privacy page](../README.md)<br>
> **[Comment on issue #36](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/36)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-36/)<br>
> Pages: **work/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, 12:34 UTC. [The page](privacy.html), and [the proof of each sentence](proof.html). **Nothing is live, and nothing is counted.** The day of the change is written on the day of the release.

It is made from the design of rm-34. Each sentence stands in `src/text.txt` with its proof: the exact words of the design, of the code of the counter (sg-obs v1.6.4), of the page of today, or of SGit Send. The build looks each one up, and stops when one is not there: tried.

## Three things in the design that have to be put right
1. **Do Not Track and Pause.** In one place the design says that nothing is sent. In another it says that these visits are "counted only as views without a code". The code of the counter sends nothing. So they cannot be counted at all, and the page says that nothing is sent. The report should not promise a number for them.
2. **The note when somebody leaves a page.** The counter sends one, with the seconds and how far down the person got. The design's list of what is in a note does not have it. The page says it.
3. **A message and its note.** The question at the end (rm-33) asks for no name. Its words have the page and the minute. The note *feedback.sent* has the page, the hour and the random code. On a quiet day the two could be matched, and then a message without a name belongs to a browser with a history. **Decided by cl-1.rm.conductor on 30 December:** the note is counted with `SGObs.alone`, which carries no code, and the words have the day and no time. The number for step 5 is messages, and not people. One thing is left: the box itself sees when each of the two arrives. So the step that empties the box has to forget that time.

## To decide, in the dashed boxes
1. Who reads the notes and the totals.
2. How long we keep them.
3. If a person can have the notes of their browser deleted, when they send us their code.
4. Who reads the words of rm-33, and for how long we keep them.

**And one for a person who knows the law.** The random code is kept in the visitor's browser. The README of the counter says that this falls under the rules of the UK and the EU for storing things there. For the UK, law firms write that since February 2026 there is an exception for statistics, with clear information and an easy way to say no. I could not read the page of the ICO, which refuses programs, and I did not look at the EU. **Is a page in the foot enough, or does the site have to say it on the first visit?** I do not know, and I am not the one to say.

## Checked
Each proof, by a program. Chromium at 320, 390 and 1280 pixels, with axe-core.

## Not checked
The counter itself was read, and not run. If a person understands the page. The parts about email and payments were not touched, and one of them speaks of "the only two things on this site that send anything", which has to change too: it is with the old words.

Cost: not known, because the session gives no number while it works. No paid tool was used. Words CC BY 4.0, code Apache 2.0.
