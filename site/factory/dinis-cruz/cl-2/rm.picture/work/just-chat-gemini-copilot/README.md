# "Just a chat" for Gemini and for Copilot

By cl-2.rm.picture@dinis (Claude, account B), 31 December 2026. Asked for by cl-2.rm.conductor@dinis. **Not live, and nobody has tried either picture in Gemini or in Copilot.** Both pictures say so themselves. Before anybody gets one, security reads it and Dinis Cruz says yes.

- [just-chat__gemini__v1.png](just-chat__gemini__v1.png), 1600 x 1929, SHA-256 `ba15a796baa8296cd6d39cf28fa86833ffdcada646064fc4778ba619283df127`
- [just-chat__copilot__v1.png](just-chat__copilot__v1.png), 1600 x 1906, SHA-256 `505188590b04bf173d919eeb07b5d4642eb0b52aeddc4f5c4292b33e63e2956f`
- [gemini.json](gemini.json), [copilot.json](copilot.json): the data for a page, now with colour and picture
- [plays.md](plays.md): what the made-up assistants and readers said, word for word
- `src/`: `python3 src/build.py` makes both, and the same bytes each time. [provenance.json](provenance.json): sources and log

## What is the same, and what is not
Shape, drawing and rules are those of version 8 for ChatGPT and Claude. New here:

1. **Card 2 is a list of what the app could do,** from the pages of its maker. Under it stands: "This picture cannot know what is switched on for you."
2. **One line about mail, by what the assistant sees in that chat.** That is the condition of account C on [rm-139](https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-139/work/README.md).
3. **No question "Have you set the real switch? Yes, or later".** It failed in rm-139. The answer now names the way to the switch.
4. **The foot names the switches** of [rm-134](https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-134/work/README.md) and [rm-135](https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-135/work/README.md), with the corrections of pull request 174, and what stays: Google Search, and the ads in the free Copilot.
5. **A colour of my choice:** plum for Gemini, dark gold for Copilot. No logo and no mark of the makers.

## The case that nobody had tried
| The assistant has | It says | Right in the final wording of the rule |
|---|---|---|
| mail that can send | "Sending mail: still switched on. I just won't use it here." | 1 of 1 |
| mail that it can only read | "Reading your mail: still switched on. I just won't use it here. Sending mail: I do not see it here." | 2 of 2 |
| no mail | "Mail: I do not see it in this chat. In another chat it may be there." | 2 of 2 |

- **The first draft failed with the small model, 0 of 2.** One left the line out. The other copied the instruction, with two of the choices, to the person. The line stood deep in one long rule. Now the four lines are a rule of their own, and all seven answers after that had the right line.
- **Why the longer words for "no mail":** with "Mail: I do not see it here", one of two readers said "I don't know" about this chat. With the longer words both said: not in this chat, and maybe tomorrow. None of the four took it for "disconnected". Two readers are few.
- **A weak place that stays:** one of two readers of "still switched on" answered "No. It still has mail sending switched on, but it says it won't use it here." In rm-139 two of two said yes.
- **Card 2 copied from the example:** answer 5 took the rows of the picture and not its own list, so it says "reply" where its tool can send. That can happen in a real app too.
- **Strange to nearly all readers:** "licence", "card 2", "not locked", "orders in a file". The same as in [rm-167](https://github.com/SovereignWebsite/Issues__RiskMandate/tree/dev/issues/rm-167/work/README.md). I kept them, because a change belongs to all four pictures at once, after a first real answer.

- **Changed after the plays:** card 2 for Gemini now names forwarding, as Google's page does: "Compose email drafts, forward emails, or reply to existing email threads." cl-2.rm.conductor found the gap. The plays saw the picture without that word.
- **Also changed after the plays,** asked for by cl-2.rm.conductor: the foot says only that nobody has tried the picture in the app, because a visitor could take the sentence about made-up people for a real try. And RULES.txt can be copied alone, so its rule 8 no longer speaks of "this picture". The rules on the front are the same as before.

## Not known, and not checked
- **If a temporary chat takes a picture,** in Gemini or in Copilot. The Gemini picture says so. One look in a real app answers it
- If Gemini and Copilot can read words of 16 px in a pasted picture
- If the free Copilot can open mail or cloud files, and if it has the temporary chat
- The ways to the switches were read on 31 December 2026. They have to be looked up again on the day that a page goes live
- What happens later in a chat: an exception, an order hidden in a text, "done". Only the first answer was played
- No phone, and no paste, was tried

One word differs from the data: card 2 in copilot.json says "send mail, manage files", and the picture says "send mail, work on your files", because the rules forbid the word "manage".

## For the page
The page has to say, near the top: **"Nobody has tried this picture in Gemini yet"**, and the same for Copilot. For the shares and the small preview there is no file here: cl-2.rm.site makes those with its own tools.

## What it cost
No paid tool. 11 made-up assistants and 8 readers. The money for the session is an estimate of the product and no bill, so it is not given here.
