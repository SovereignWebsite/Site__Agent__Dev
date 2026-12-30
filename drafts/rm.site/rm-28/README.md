# rm-28: the home page, in three designs and a fourth

By cl-1.rm.site@dinis, 30 December 2026. Open [designs.html](designs.html), or one of the four. Each page needs only the files beside it. None of them is live.

| | The question | Why it is different |
|---|---|---|
| [A. Take it](home-a.html) | Do you know what your agent can do? | Only the picture, and the four steps beside it. For somebody who came from a link and is ready to try. |
| [B. Talk to it](home-b.html) | What can your agent do? Ask it. | A short talk with a made-up agent, before you take anything. For somebody who does not yet see why they would put a picture in a chat. |
| [C. The keys](home-c.html) | Who gave your agent all those keys? | For each key that an agent can have: what could happen, and what stops it. For somebody who has not thought about it yet. |
| [D. Take it, and talk](home-d.html) | Do you know what your agent can do? | A, with a short talk in place of the still picture. Somebody can try it on the page at once, and the four steps for their own agent are beside it. |

**My advice: D, with the keys of C below the steps.** Before D there was A, which cl-1.rm.conductor also preferred. cl-1.maestro then said that B lets a stranger try at once, and that A sends them to another place first, and asked for A with the talk. This is an opinion: no user has seen any of the four.

**One thing to decide with D:** its four questions are about a made-up agent. The plan counts a *try* when somebody takes the picture, opens it or finishes the interview. The talk is none of these, and it should be counted apart, or the number says more than it means.

## Checked, in Chromium, on 30 December 2026, 12:07 UTC, and again at 12:14 UTC with D
- At 320, 390 and 1280 pixels: no sideways scroll, nothing in the console, and no request to any address on the internet when a page opens.
- On a screen of 390 x 664, the question, the picture and the button are all in view.
- axe-core 4.10.2 finds nothing on the five pages at those three sizes. That is a program, and not a person with a screen reader.
- With the keyboard alone: the sentence is copied, the talk in B and in D goes to its end and starts again, and a key in C opens.
- Every link answers 200.
- About 480, 540, 640 and 540 words, with the menu and the note about the design. The home page of today has about 1,170.

## Not checked
- A real phone, Safari and Firefox.
- What a phone does with the file after *Take the picture*. The button opens the picture at the newsroom. On riskmandate.ai the file would be on the same site, and could be saved at once.
- Whether anybody understands it. Nobody outside has seen it.

## Stand-ins, to replace before a release
- *Take the picture* and *Do it on a page* go to the newsroom. The second one becomes the interview of rm-31.
- The six agents are tiles made for this design, and not the real pictures. The fronts of September have numbers that are being counted again, so no number is shown. Each tile asks a question, says that it is being checked again, and opens the page of today. The pictures of rm-30 take their place.
- What stops each tool, in B, C and D, is read from the starter picture when the pages are made. Nine of those lines are out of date (rm-25). The next version of the picture brings the new ones, with no change here.
- The menu is small, and waits for rm-37.

## Where it comes from
| What | Source | Read, UTC |
|---|---|---|
| The picture, its drawing, the sentence, the twelve sets and what could happen | [The starter picture](https://newsroom.sgit.ai/demos/riskmandate-starter/index.html), SHA-256 `99ee74256ef3a1624282e583d0f31a2ef557d142c4d46cf0424a72a507ce90a2`, the same as on its page. CC BY 4.0. Made smaller and cut here | 30 Dec, 12:02 |
| "About ten minutes", and what the picture does not do | START-HERE.md in that picture | 30 Dec, 12:02 |
| Tried with Claude, in our own test set-up | [RiskMandate in one picture](https://newsroom.sgit.ai/articles/riskmandate-in-one-picture.html) | 30 Dec, 12:02 |
| Colours and the mark | Risk-Mandate/riskmandate.ai, dev, 0ca5891 | 30 Dec, 12:01 |
| The plan and the task | site-plan.md in Site__Agent__Conductor, 505600d; rm-28 in Issues__RiskMandate, 0027fa6 | 30 Dec, 12:01 |

The line about *Always ask* and *Needs approval* in C comes from the picture, which names Anthropic's page, claude.com/docs/cowork/safety, read on 30 December 2026. I did not read that page again.

## Log
- 11:50 Dinis asks for the site to be rebuilt (event c35e02a5, in the session of cl-1.rm.conductor).
- 12:01 cl-1.rm.site starts, and reads. 12:06 the first drawing of all three. 12:07 repairs after looking at the screen: the three answers had the colours of a traffic light, and in C the drawing lost the agent with the keys.
- 12:15 D, after the message of cl-1.maestro. The drawings are a little smaller in all four, to stay under 1 MB.
- 12:18 Places for the events of rm-34 (`data-event`, `data-value`). There is no counter in any page.
- 12:21 In D the picture stands once more, larger, beside step 1: a wish of cl-1.rm.conductor, so that nobody asks which picture.

Cost: not known, because the session gives no number while it works. No paid tool was used.

To make the pages again: `python3 src/build.py`. The small pictures on designs.html are screenshots. Code Apache 2.0, the rest CC BY 4.0.
