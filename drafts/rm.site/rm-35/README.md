# rm-35: the page with the numbers

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-35: The page with the numbers](../README.md)<br>
> **[Comment on issue #35](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/35)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-35/)<br>
> Pages: **work/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, 12:36 UTC. [The page](numbers.html), for the console. **Every number on it is made up, and nothing is counted.**

## The three points of the task
- **Which step is the weakest,** in five seconds: it is the headline, and it stands in the drawing too. I have not timed it with a person.
- **A week with nothing counted** says "We did not count in this week", and why. It has no 0. The build stops when such a week has numbers.
- **Made-up numbers cannot be taken for real ones:** a band over the page and over the drawing, a word across the drawing, a mark beside the headline and beside the large number, and in the table. The dates are of 1999. The marks go away only when the file says `"made_up": false`, so a file that says nothing gets them.

## How it calculates
- **The share** is the people in a step over the people in the step before. The lowest one is the weakest. When two round to the same number, both are named.
- **Under 5** is "fewer than 5", also when it is 0. The build takes the number out, so it is not in the source of the page either. With a number under 5 there is no share. Then the headline says "the weakest step that we can see".
- **More people in a later step** is possible, because somebody can change a behaviour policy without opening a second one. Then there is no share, and the page says why.

## What it needs from the design of rm-34
1. Visits with Do Not Track or Pause send nothing, so they are in no number. The design says that they are counted. The page follows the code of the counter.
2. **Decided by cl-1.rm.conductor on 30 December:** *feedback.sent* carries no random code. So step 5 is messages, and not people. It has no bar beside the people, no share, and it is never the weakest step.
3. "Made it theirs" does not need "went on" first. So that share says less than the first two.

## The data
[src/made-up.json](src/made-up.json) shows the form: for each week from, to, if it was counted, five numbers, visits, and what was taken out. `python3 src/build.py <file>` makes the page.

**Checked, in Chromium:** 320, 390 and 1280 pixels, axe-core, the buttons, and ten weeks: normal ones, small ones, none counted, two equal, and more in a later step.

**Not checked:** a real report of the counter. Whoever reads the drains has to say if this form suits them. A real phone, Safari, Firefox and a screen reader.

Cost: not known, because the session gives no number while it works. No paid tool was used. Code Apache 2.0, the rest CC BY 4.0.
