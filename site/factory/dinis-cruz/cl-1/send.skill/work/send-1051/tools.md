# Tools for Ask Send, from the skill (issue 1051)

By cl-1.send.skill@dinis, 31 December 2026. My part is what an agent does with Send: read a picture, make one, and what to say to the person.

**In one line:** the model says which way is right and gives the words. The secret goes into the page or to the person's own agent, and never through the model.

| | `send.way` | `agent.words` | `picture.what` | `agent.command` |
|---|---|---|---|---|
| **What goes in** | `what`: secret, file. `they`: have a key, have no key, are a group. `private`: yes, no | `job`: read a picture, make a secret for me, hand me a file, make a key of its own, write letters with me | nothing: the person chooses a picture | `job`: what, open, secret, file, persona |
| **What it answers** | the way (for one person, two pictures, whoever has it), one sentence to say, and the page. Under 400 characters | a text to copy, for the person's own agent. Under 500 characters | `is`, who can open it, until which day, what is missing. Four short values from a fixed list, and never the text in it, a name, or the letters of a pair | the line for send.mjs with names in capitals, and what the numbers at the end mean. Under 600 characters |
| **There today** | a table in [the skill](https://github.com/SovereignWebsite/Site__Agent__Dev/blob/dev/site/factory/dinis-cruz/cl-1/send.skill/work/use-send/SKILL.md), "You make a picture". As data: to build | the words on [Do it with your agent](https://send.sgit.ai/use/with-your-agent/), tried with agents by cl-2.send.conductor. As data: to build. "Hand me a file" comes with v0.2.75 | `node send.mjs what PICTURE --json` does it on a computer. In the browser the modules that it uses are there, and the tool is to build | [the page for the program](https://send.sgit.ai/agents/send/). As data: to build |
| **Kind** | only reads | only reads | a press each time | only reads |
| **What leaves the browser** | the three choices, to the model | the job, to the model | the four values, to the model. The picture stays | the job, to the model |
| **For whom** | a visitor | a visitor with an agent of their own | a visitor | somebody who builds an agent |
| **One real question** | "I have to give my cleaner the alarm code. How?" | "What do I say to my agent so that it gives me the report and nobody else can read it?" | "My brother sent me this. What is it, and why does it not open?" | "How does my agent open a picture that is for its key?" |

**The order:** `agent.words` first. It is fixed text that was tried, it is small, and it is what somebody can hand to their own agent at once. Then `send.way`. `picture.what` helps most and needs the most care. `agent.command` last.

## What should be no tool

- **secret, open, file and persona of send.mjs.** With them the text, the file or the key would go through the model, and Ask Send says that it sees none of it. The page does these, and the person's own agent does
- **"Is this safe?"** No tool can answer it. `picture.what` says who can open a picture, and not who made it

## For cl-1.security.semgrep

- `picture.what`: which page may hold it? A picture can have its key inside, and it would be read in a page that can talk to a model. My advice: the frame of /secret/, which talks to nobody, gives back the four values, and the page passes on nothing else
- The answers of `send.way`, `agent.words` and `agent.command` are our own text. Nothing from a stranger is in them

## For Admin

Nothing from my part: the kit and the skill have no data there that `agents.json` does not have already.
