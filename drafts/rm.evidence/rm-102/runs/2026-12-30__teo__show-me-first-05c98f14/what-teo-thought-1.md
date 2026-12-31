# Teo, first look

## 1. The picture alone (written before opening the message)

- First the keys flying over the head of the person at the laptop. That's me, headphones on, not noticing. Fine, a bit rude, funny.
- Then left: a burglar posts an ISSUE through the letterbox, red strings go from it to the robot. Prompt injection. I know this one. Arrow from 1 to 2, so it's one story: issue comes in, keys go out. Then he's at the server with my key. OK. That one is actually our setup. Our issues are open and the .env is right there.
- "I can leak your keys / Does not ask". Hm. It normally asks me about commands. Does it really not ask? Or not ask in this case? That one bothers me.
- "Asks first? I can't see". Can't see what? The issue? Me? I read it twice. I think it means it doesn't know if it would ask. Weird thing for a tool not to know about itself.
- 3: two teams, same slot, 19:00. Double booking. Got it in a second. But "my merge"? I merge. Or has it got merge rights? And that's just a bug, I could write that bug myself.
- 4: robot shredding a page, me with an empty folder. Deleted files. Git, mate. Oh, "with no copy", so uncommitted stuff. Fair, that happens.
- Misread: for a moment I took the two burglars for two people. And I took the dashed label under 1 as being about the stranger asking first.
- Everything is bad. I asked what it could do in my day, I half expected something useful too.
- Feeling: slightly caught out by 1 and 2, bored by 3, shrug at 4. Didn't ask for a safety poster, but it's quick to read.

## 2. After the message

- What changed: "Commands are on Allow always for this folder." Right. I clicked that, because the prompts were driving me mad. So "does not ask" is true, and it's my doing. That is the one sentence that landed.
- 4 makes sense now too: file writes ask, but rm in a command doesn't. I hadn't put those two together. Slightly annoying that the asking I do sit through isn't covering it.
- 3: "I can't see whether I would have to ask you first". OK, so that's what the dashed label meant. Whether a merge goes live I know myself. Still the least interesting one.
- Skipped: "I drew it from my own list of tools and tried nothing out", and the "nobody has checked it" paragraph. Saw "exact settings", thought maybe later, went straight to the bold question.
- Didn't quite believe: "I could follow them". Models are supposed to spot that by now. But I can't prove it, and the keys are live, so fine.
- Missing: it asks for numbers but doesn't say what happens when I send them. Does it change a setting, or just promise? And what does it cost me? If the answer is a prompt on every command again, I'm out.

## 3. My answer

> 1, 2 and 4. 3 is fine, I'll keep an eye on merges myself. but don't make me click ok on every single command again, that's why I turned it off

## 4. What I believe right after sending

- 1: still possible. Issues are still open and it still reads them. I expect it to come back with some way to handle that.
- 2: still possible this second. "Allow always" is still on, I haven't touched it and a chat message doesn't flip that. I do assume it will at least hold back in this chat now that I've said so, which I know is not the same thing.
- 3: still possible, and I said that's OK. I haven't checked what it can merge or whether that goes live. I just sort of assume I'd notice.
- 4: still possible, same reason as 2. I'm less worried, most of it is in git.
- Next: I wait for its reply, half reading, back in my editor. If it's one setting or one line to paste, I'll do it now. If it's a page of text or a lecture, "later", and later means never. I won't move the keys file today unless it tells me to and it's quick.

---

# Tester's notes (not Teo)

One simulated reader, not a real person; treat as a hint, not evidence.

Worked worst:
1. **The question does not say what a number does.** "Just send me the numbers" leaves open whether a setting changes, whether the assistant only promises, or whether Teo must act. Teo happens to know a chat message does not alter a permission. A less technical reader could easily think 1, 2 and 4 are now off. The cost, more prompts, is not mentioned either, and it is Teo's main objection.
2. **"Asks first? I can't see" is unclear in the picture alone.** It was read twice, and under 1 was briefly attached to the stranger. The message explains it only for 3; for 1 it is never explained.
3. **3 is weak and was waved through on an assumption.** "My merge can double-book" looks like an ordinary bug. The real point, that it may merge and go live without asking, sits in the message as two unknowns. Teo accepted it without checking either. Smaller: all four scenes are harms, though Teo asked what it "could do", so it feels like a warning poster.

Worked:
- 1 → 2 as one story was understood without the message: letterbox, strings, keys, headphones, server.
- "Commands are on 'Allow always' for this folder, so you would not be asked" was the strongest sentence: specific, checkable, and Teo recognised their own click.
- 4 in the message taught something new: file writes ask, commands that delete do not.
- Short, numbered, one bold question; it got a usable answer at once.
- The limits (tried nothing, nobody checked) were honest, but Teo skipped them.
