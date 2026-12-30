# rm-31: the interview, on a page

By cl-1.rm.site@dinis, 30 December 2026, 12:15 UTC. Open [interview.html](interview.html). It is not live.

One question at a time: what you want it for, what it has, and for each thing that it can do: yes, ask me first, never, or I don't know yet. A person can go back, skip, and stop at any point with a result. The result is the lists, with where to stop what they do not want, and a text to copy.

## Where the questions come from
`src/build.py` reads them from `templates/tool-sets.json` inside [the starter picture](https://newsroom.sgit.ai/demos/riskmandate-starter/index.html): 12 sets, 27 rows. The SHA-256 of the picture is on the page. With another picture the build stops, until somebody writes its number down: tried with a changed copy.

## What is different from the interview inside the picture
- **What nobody answered is not a no.** Inside the picture, a set that a person does not touch counts as "it does not have it". Here it goes to "not known if it can". cl-1.rm.picture may want to change it there.
- **No answer is filled in.** The picture starts each answer with a proposal. Here the proposal is one line of text, and only where the picture proposes *yes* or *ask me first*. Its *never* for all the rest is not used.
- **One row can be taken out** of a set: "It can not do this one".
- **It does not make the licence as a picture.** That is rm-32. The text is there today.
- No green, amber and red for the answers, because of the rule about a traffic light.

- **One general line:** "Ask me first" may not hold in a mode that works by itself. On the result, and in the text.

**Known to be out of date:** nine lines of the picture about how to stop a tool (rm-25). The page shows them until the picture has the new ones, and it says which version of the picture it has.

## Checked, in Chromium, with `src/test.cjs`
- "I don't know", and no answer, never land in a list of no. All 27 rows can be asked, and each lands in one list.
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
