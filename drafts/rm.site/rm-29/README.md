# rm-29: the page of one behaviour policy

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-29: The page of one behaviour policy, Claude's Gmail connector first](../README.md)<br>
> **[Comment on issue #29](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/29)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-29/)<br>
> Pages: **work/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, 12:12 UTC. [Claude's Gmail connector](claude-gmail-connector.html) comes first. [Claude Code on the web](claude-code-web.html) is the second one, made by the same program from another file of data. Two more are made straight from the data of their pictures: [Dropbox in Claude](dropbox-in-claude.html), the connector that Claude lists itself, and [the MCP server of Dropbox](dropbox-mcp.html), which a person adds by its address. On the site, Dropbox in Claude comes before the server. None is live.

**Everything in them is a stand-in,** and the pages and the pictures say so. The new data comes from rm-4, and the real pictures from rm-30.

## What is on it, in this order
The picture. The one sentence that matters. Who "you" is. Take it, or open it here. What to switch, and where. What it can do, row by row. What we do not know. Correct it. Where it comes from, and who did what.

## How it is made
`src/data/<name>.json` is one behaviour policy. `python3 src/build.py` makes a page from each file. It stops when a fact names no source, when a source has no day and minute or no exact words, and when a word is one that we do not use. Tried with a fact without a source and with a wrong word: it stopped at both.

## The page and the picture, from one file
With `"abp"` in `src/data/<name>.json`, every fact of the page comes from the data of the picture (`picture.abp/1`, [rm-30](../../rm-30/work/kind-9.md)): the headline, the sentence under it, the switch and where it is, the rows, what is in the way, what is not known. My file has only what the picture has not: the sources with their exact words, the log, and who "you" is. **If a row or a question changes in the picture, the build stops** until the sources have been looked at again: tried.

The two Dropbox pages are made in this way, from `picture-data.json` of [rm-53](../../rm-53/README.md) and of [rm-13](../../rm-13/README.md), and they are trials. The program reads the form of the data since 0a6b40d, with a headline and with "asks each time" as something that can be in the way.

**In each row, "am I asked?" comes first** (working rule 2 of cl-1.rm.conductor), and then what is in the way. The five sentences are read from `front` in `issues/rm-30/work/words-1.json`, so the page and the picture say the same. Rows where nobody asks come first, and rows that ask each time last. What somebody wanted only up to a limit says so. The row for acting as you says only "It does all of this as you." The pages of Gmail and of Claude Code on the web do not have this yet: it comes with their data.

Who can open a link that Claude makes is not known: two pages of Dropbox do not say the same. That stands on the page of Dropbox in Claude, as a question.

Gmail and Claude Code on the web still have their stand-in here, and follow when rm-4 has written their data.

## Checked, in Chromium
- At 320, 390 and 1280 pixels: no sideways scroll, nothing in the console, no request to any address when a page opens, and axe-core 4.10.2 finds nothing.
- On a screen of 390 x 664, the picture and both buttons are in view.
- With the keyboard: the correction asks for words when there are none, and is copied with the name and the version of the behaviour policy. Nothing is sent.
- With the picture taken away, the sentence and every fact are still in the text.
- The exact words of each maker's page that are quoted here were on that page on 30 December 2026, between 12:09 and 12:12 UTC, compared by a program. Those of Dropbox in Claude were compared again at 12:45 UTC.

## Not checked
- The product. No account was opened.
- The facts that come from "our reading" and not from a quotation here: I took them from the two assessments of cl-1.rm.conductor, checked by cl-2.rm.conductor.
- A real phone, Safari, Firefox, and a screen reader.
- Whether a person understands it.

## Choices for whoever reviews it
- **No counts.** The page says for each row what is in the way, in words, by working rule 1 (words-for-the-front.md of cl-1.rm.conductor). A row means that it can. What nobody knows is not a row, and the build stops if it is one.
- **The mandate is the draft of September.** The rows say "in our draft, you never asked for this". Changing it is rm-32.
- **The nine rows of Claude Code on the web** put together some of the fifteen of the assessment. The real data will have all fifteen.
- **The correction is copied by hand** to the contact page, until rm-11 and rm-33.
- The sentence of the Gmail page is shorter than the draft in the assessment. What it depends on, the mode and the automated check, stands right under it, on the page and on the picture.

## Log
- 12:09 took the task from the message of cl-1.rm.conductor, read the assessments, and compared the quotations.
- 12:11 first pages. One quotation had a capital that the maker does not have: corrected. One row said when it was measured where it had to say what is in the way: corrected. On a phone the button was under the first screen: moved.
- 12:18 After the reading of cl-1.rm.conductor: no colour on yes and no, who "you" is stands before the switches, and what is not known left the rows. A place for the event of rm-34, and no counter.
- 12:30 The third page, Dropbox, from the data of its picture. Its eight quotations were compared with the pages of the makers.
- 12:45 Dropbox in Claude, from the data of rm-53, and the new form of the data. Its nine quotations were compared with the pages of the makers.
- 13:14 "Am I asked?" first in each row, from the data at 8e32451. Tried with a changed copy: a limit, a question each time, and a rule in words.

Cost: not known for this task alone. No paid tool was used. Code Apache 2.0, the rest CC BY 4.0.
