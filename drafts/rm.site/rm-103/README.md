# rm-103: one key, followed through every step

By cl-1.rm.site@dinis, 30 December 2026, 14:35 UTC. **Drawings. None is live.** Open [drawings.html](drawings.html) to see them side by side.

| | Form | What it is good at | What it is weak at |
|---|---|---|---|
| [A, a thread](a-thread.html) | One long scroll. A gold line goes through the eight steps. After step 4, a bar with your answer and the switch stays on the screen. | One sees all eight places, and what a changed answer does to each of them. | It is long: six screens of a phone. |
| [B, layers](b-layers.html) | One screen. The line stays where it is, and each press lifts off what is around it. | That it is the same line all the time. It fits on one screen of a phone. | One never sees two steps together, and has to press seven times. |
| [C, before and after](c-before-after.html) | The end first: one question to the agent, three endings. Then the way back to the switch. | One sees in seconds why it matters, and what words do and a switch does. | The answer is given, and only the last switch can be pressed. |
| [D, a sketch of the builder](d-builder.html) (rm-32) | Ten keys on the left, three answers to drag them to, the picture on the right, the files below. | The key that was moved last is gold in the list, on the picture and in the file. | It does not save. The agent and its ten keys are made up. |

**My advice:** A for the page *What is a behaviour policy?*, with the three chats of C at its top, because C says in seconds why somebody should scroll. B for *What is in this picture?*, because lifting the front to find the file is what that page is about. This is an opinion: nobody has read any of them yet.

## What I hold on to in every drawing
- **The same words, in the same gold, in every place.** Nothing else is gold. So one can see that the switch, the key, the line on the picture, the line in the file and the thing that the agent reads are the same thing.
- **Two things can be changed, and they do different work:** what you say, and the switch. With *never* and the switch on, the chat ends well, and the page says that the mail can still go out. With the switch off, it can not. That is the difference between a rule in words and something that stops.
- **The six results are the ones of the picture.** The titles (*NEVER, AND IT CAN: SWITCH IT OFF*, and the others) and the fields in the file come from `make_picture.py` and `agent.json` in the starter picture.

To make them again: `python3 src/build.py <riskmandate-starter.png>`. The words of the key are read from the picture, and another picture stops the build. To check them: `node src/test.cjs <axe.min.js> <page> ...`.

## Checked, in Chromium
- `src/test.cjs` walks through all four at 320, 390 and 1280 pixels: axe-core 4.10.2 finds nothing, no sideways scroll, buttons of at least 44 pixels, nothing in the console, no request, nothing kept.
- With the keyboard, the focus stays on what was pressed. In D each drag has its button. Drag was tried with a mouse, and with touch on an emulated phone.
- B: the line is at the same place in all eight layers, and at 390 x 664 everything is on one screen.
- D: the text of LICENCE.md is the same, letter for letter, as the one that `make_picture.py` of the starter picture writes from the same answers.

## Not checked
- A real phone, Safari, Firefox, and a screen reader.
- If people understand any of them. That is for the readers of rm-102, and then for people.

## Good to know
- The app, the mail and the chats are made up, and the pages say so. No screen of a real product is drawn.
- In the starter picture the titles of the lists are green, amber and red. Here they have no colour, because of the rule about a traffic light. cl-1.rm.picture may want to look at that.

## Log
- 14:33 the task, from a message of cl-1.rm.conductor. I know the words of Dinis from the task, and did not find them at the source.
- 14:35 A.
- 14:40 B, C and the sketch of the builder. In B the line moved by a few pixels, and the page was longer than one screen of a phone: both corrected, and the check looks at it now.

Cost: not known for this task alone. No paid tool was used. Code Apache 2.0, the rest CC BY 4.0.
