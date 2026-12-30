# rm-31: the interview, on a page

<!-- nav: made by nav.py, do not edit by hand -->
> [All issues](https://sovereignwebsite.github.io/Issues__RiskMandate/) / Part of [rm-26](../../rm-26/README.md) / [rm-31: The interview, on a page](../README.md)<br>
> **[Comment on issue #31](https://github.com/SovereignWebsite/Issues__RiskMandate/issues/31)** · [This issue on the web](https://sovereignwebsite.github.io/Issues__RiskMandate/issues/rm-31/)<br>
> Pages: **work/README.md**
<!-- /nav -->

By cl-1.rm.site@dinis, 30 December 2026, 12:15 UTC. Open [interview.html](interview.html). It is not live.

One question at a time: what you want it for, what it has, and for each thing that it can do: yes, ask me first, never, or I don't know yet. A person can go back, skip, and stop at any point with a result. The result is the lists, with where to stop what they do not want, and a text to copy.

## Where the questions come from
`src/build.py` reads them from `templates/tool-sets.json` inside [the starter picture](https://newsroom.sgit.ai/demos/riskmandate-starter/index.html): 14 sets, 35 rows, since 13:22 UTC from the repaired picture (trial 2, 8fa792e0...). The SHA-256 of the picture is on the page. With another picture the build stops, until somebody writes its number down: tried with a changed copy.

## What is different from the interview inside the picture
- **What nobody answered is not a no.** It goes to "not known if it can".
- **No answer is filled in.** The first idea of the picture is one line of text, and only where it has one.
- **One row can be taken out** of a set: "It can not do this one".
- **It does not make the licence as a picture.** That is rm-32. The text is there today.
- No green, amber and red for the answers, because of the rule about a traffic light.

- **One general line:** "Ask me first" may not hold in a mode that works by itself. On the result, and in the text.

**Two things that only show when the answers are together,** on the result and in the text:
- *It can read what strangers write, and it can also send.* This is the new question of the picture, and the page answers it from what a person said that it has. "Never" does not take it away, because a rule in words stops nothing.
- *It can run any program, so it can also read the keys on that computer.* It shows when somebody says never to the keys. The point is from START-HERE.md in the picture.

## Checked, in Chromium, with `src/test.cjs`
- "I don't know", and no answer, never land in a list of no. All 35 rows can be asked, and each lands in one list.
- **Nothing is sent.** During the whole way through, the browser asked for no address. The page has a content security policy that lets it open none: a request made on purpose from inside the page was refused. Its code has no call for the network, and it keeps nothing in the browser.
- The whole way with the keyboard, and the focus moves to each new question.
- axe-core 4.10.2 finds nothing on any step. No sideways scroll at 320, 390 and 1280 pixels.

## Not checked
- A real phone, Safari, Firefox, and a screen reader.
- If people know what their agent has. That step is the hardest one, and it is long on a phone. The page gives them a sentence to ask it.
- The time that it takes. "About ten minutes" is what the picture says.

## Good to know
There is a place for the events of rm-34, and no counter. The policy that keeps the page from sending has to be opened for that counter alone, on the day that it goes in.

Links to other pages work: they leave the page when a person presses them, and carry no answer. The answers are gone when the page is closed, and the page says so.

Code Apache 2.0, words CC BY 4.0. Cost: not known, because the session gives no number while it works. No paid tool was used.
