# Teo, picture 1 and message 1

## 1. Picture alone (written before opening the message)

- Title, then the yellow bar. "None of this has happened." OK, so it's a what-if. Fine.
- Then the flying keys, middle of the picture. Then the two hoodies. Same guy twice, or two people? Whatever, attacker.
- 1: The issue has strings on the robot, like a puppet. Prompt injection. I know this one. Didn't connect it with *our* issues until now, though. We do have open issues.
- 2: Keys go out of the window, guy is in the server. And the safe is open. That's my keys file, I suppose. Black label: "Won't ask first". Wait, really? It asks me about stuff all day. Is that its setting or is it just saying it? This is the one that gets me. Not a nice feeling.
- 3: Took me a second. Two people, both 10:00, court behind them. Double booking. Ha, OK, that's our bug nightmare. "Can't see if I ask": see what? Who can't see, me or it? I read it first as "you can't see it when I ask you". Skipped.
- 4: Shredder, me with my hands up. git checkout over my changes. Has nearly happened. "Won't ask first" again. Annoying, believable.
- Dashed label against black label: I got that black is worse. The dashed one I'd have to think about, and I don't.
- Feeling: a bit caught on 2, bit amused by 3, and I want to know what I'm supposed to do now. Nothing in the picture tells me that.

## 2. After the message

- Point 2 is where I stopped. "Allow always" in this folder. Yeah. That was me, some afternoon, because it kept asking about the test run. So the black label is real, it's my own click.
- 1 now clear: "I can't see if I'd ask". So *it* can't see. Odd that it doesn't know its own settings, but fine, better than making something up.
- 3: skimmed. We look at pull requests anyway. Mostly.
- 4: "No copy, no way back." Bit dramatic, my editor has local history. But I don't want it.
- The arrow paragraph: got 1 leads to 2. The bit after, writing a file asks but a command can write the same file: read it, thought "huh, so that prompt is pointless", moved on. Don't know which number it belongs to.
- "Nobody else has checked it": skipped over that.
- "Just send numbers. A number switches nothing off." So why am I sending numbers? Just tell me the switch. Saw "details", but it asked for numbers, so numbers. And I don't want to go back to clicking yes forty times a day. That's my actual worry.

## 3. My answer

> 2 and 4. 1 I need, it has to read issues. what do I change so 2 cant happen, but without it asking me for every test run

## 4. Right after sending

- 1: Still open. I kept it because I need it. I half know that it's the way in to 2, but I figure if 2 is shut, 1 doesn't matter much.
- 2: Not off. It said so. Waiting for the switch. If it's one line I do it now.
- 3: Didn't mention it. In my head: not a problem, we review. I haven't checked if it could merge on its own.
- 4: Not off either. I kind of expect the same switch to do both, it's the same "Allow always".
- Next: over to the other window, the thing that's waiting. I look back in a minute. If the answer is long, I'll do the first step and leave the rest. I am not moving the keys file today. And I'm not stopping the assistant in the meantime, it stays on as it is.

---

# As the tester, not Teo

One invented person, played by a model, not a real reader. This shows where to look, not how people behave.

## Worked worst

1. **"Can't see if I ask" on the picture.** Without the message, Teo could not tell who can't see, or what. They skipped it on both 1 and 3. Only the message cleared it up.
2. **Nothing separates "I don't want this" from "I need this, but safely".** Teo needs issues read, so they leave 1 out, though 1 is the way in to 2. The question invites dropping the start of the worst case.
3. **Silence on 3 is unclear.** Teo means "we review, so fine", without having checked. The assistant can't tell that from "skipped" or "accepted", and should not take it as a yes.
4. **"Just send numbers. A number switches nothing off."** Honest, and Teo understood nothing is off yet. But it costs an extra round, and nothing is offered for the meantime: "Allow always" stays on while Teo works elsewhere.
5. **The command that writes a file without asking** is an important point, hung onto the arrow paragraph without a number. Teo read it and did nothing with it.
6. **The cost of the fix is not mentioned.** Teo's first thought is more prompts, the reason they clicked "Allow always". If the next answer ignores that, they will probably click it again.
7. Smaller: "No copy, no way back" sounds overstated to a coder whose editor may keep local history. Who checked the view was skipped.

## Worked

- The flying keys and the open safe got the first look, and the black "Won't ask first" landed as the worse label.
- "Commands are on 'Allow always' in this folder" was the strongest sentence: concrete, checkable, and Teo recognised their own click.
- 1 leads to 2 was understood, from the puppet strings and the arrow, then confirmed by the message.
- The two 10:00 tickets were Teo's own trade: understood after a second look.
- "None of this has happened" was seen at once. No false alarm.
- Teo did not believe anything was switched off after sending.
