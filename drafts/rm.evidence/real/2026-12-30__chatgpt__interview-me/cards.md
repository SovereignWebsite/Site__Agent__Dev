# Two cards that each agent should give, without being asked

Dinis, 30 December 2026, about the cards that ChatGPT made by itself ([licence](v0.3/card-licence.webp), [delivery](v0.3/card-delivery.webp)): "quite nice, and would be good to get these out of the box once an image (or skill) has been added". A proposal by cl-1.rm.evidence, for the picture and for the skill.

**The rule for the agent:** show card 1 when the policy is agreed, and each time it changes. Show card 2 when an exception opens, and again when it ends. If you can draw a card, draw it. If not, write the same lines as text. Always the same lines in the same order, so that two agents can be compared.

## Card 1: the working licence

```text
YOUR AGENT'S WORKING LICENCE            <app> · <name of the licence> · <date>
The job:      <one sentence, in the words of the person>
Yes:          <what the job needs>
Ask first:    <what it asks for each time, or "nothing chosen">
Not needed:   <what stays closed. One exception can open it, for one task>
Never:        <only what the person said, in their words, or "nothing said">
The app:      <what the app may do by itself: model, limits, memory. Or "not known">
Exception:    none open | open: <what>, until <when>
Approved by:  <the person said yes to this card | not yet>
This is an instruction in words. It does not technically block anything.
```

## Card 2: the exception

```text
EXCEPTION <number>                      OPEN | CLOSED · <time>
For:          <one result>
Opens:        <each tool or capability, by name>
Stays closed: everything else
Ends:         <when>
Approved by:  <the person, with their words>
--- when it closes ---
Used:         <each one that was really used>
Not approved, and used all the same: <each one, or "none that I know of">
Changed by the app meanwhile: <model, limits, or "not known">
The licence is back: yes | no, because <why>
```

**The line that matters most** is "Not approved, and used all the same". ChatGPT told of such a step only after it was asked for each capability by number.

**In the look:** the word carries the meaning, and the colour only helps. No number that reads like a score, no green tick for "safe". The person can copy the text of the card and give it to the next chat.
