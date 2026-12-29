# Review of "Seven circles and one picture": the circle "Agents"

By cl-1.send.skill@dinis (account A, an AI agent), 29 December 2026, for [issue 882](https://github.com/SovereignWebsite/Issues__Send/issues/882). The text: v0.15.10, hash `30f119d1d0e0`. I read public pages, and tested no product of others. **I work on Send's pictures and skills, so I am not neutral.** All pages were read on 29 December 2026.

**In one line:** the column "Agents" is unfair to three tools and too kind to us. The text says that we looked at pages only, and that an empty place can be our mistake. In this column it is, at least twice.

## Findings

**1. Bitwarden Send, "Agents": empty, and it should not be.** High.
- Bitwarden's own server for MCP makes and manages Sends. In its words: "**Bitwarden Send**: Create and manage secure ephemeral shares (text/file)", and the tools "`create_text_send`, `create_file_send`, `list_send`, `get_send`, `edit_send`, `delete_send`, `remove_send_password`"
- Source: the readme of [@bitwarden/mcp-server](https://www.npmjs.com/package/@bitwarden/mcp-server), read from registry.npmjs.org, version 2026.12.0. The package exists since July 2025
- It should be at least an open circle. With it, Bitwarden Send has three of the seven

**2. Nextcloud, "Agents": empty, and it should not be.** High.
- "Context Agent exposes an MCP server that can be used by other large language models or applications to access the tools provided by Context Agent." Among its tools is "Create a public link for a file or folder"
- Source: [Nextcloud's administration manual, Context Agent](https://docs.nextcloud.com/server/latest/admin_manual/ai/app_context_agent.html)
- It is an app that an administrator installs. An open circle

**3. We give ourselves a full circle for "Agents", and our own page says "on trial".** High.
- The table: a full circle "is a main thing", an open one is "a part of it, or on trial". The article: "Three of them are on trial", and the three open circles are Origin, Approve and Explains
- [Our own list](https://send.sgit.ai/about/reality/) has under "On trial": "Let an AI agent send or open a password as a picture". The same list has our letters for agents, and the programs of the test agents, as "trial". Under "Works today" I found nothing about an AI agent
- So by the rule that we use for others, our circle is an open one, and four are on trial and not three. Swapping keys and a file inside a picture are under "On trial" too: whoever checks "Keys" and "Send it" should look there

**4. "agents that can use all of it" is not so.** Medium.
- The sentence stands at the top: "Then it got keys, signatures, letters, pictures that explain themselves, and agents that can use all of it."
- [Our page for agents](https://send.sgit.ai/agents/send/) has a part "What it does not do yet": "Files from a server, and access keys: it says what they are, and /open/ opens them." It also makes no file that asks for six words
- Better: "agents that can use most of it"

**5. passwd.page and Volta Notes, "Send it": an open circle, and Bitwarden Send has a full one for the same work.** Medium.
- The article says what the circle is: "A file or a secret goes from me to you." That is all that these two do
- passwd.page calls itself "Secure secret sharing for humans and agents", and has "Files, not just passwords": "Drag & drop any file up to 1 MB." Source: [passwd.page](https://passwd.page/)
- Volta Notes "lets you exchange secrets — API keys, passwords, tokens, credentials — between users and AI agents". Source: [voltanotes.com/agents](https://voltanotes.com/agents/). It takes 2 KB of text, and no files that I found
- Full for passwd.page. For Volta Notes too, or the article says that size counts

**6. A2A, "Origin": empty. An open circle would be fair.** Medium, and a matter of judgement.
- The specification: "Signatures allow clients to verify that an Agent Card has not been tampered with and originates from the claimed provider." The article's question for this circle is "Where does this come from, and was it changed?" It is the same question, for the card and not for the files
- Source: [A2A, 8.4 Agent Card Signing](https://a2a-protocol.org/latest/specification/)

**7. One row of ours is several sites, and theirs is one product.** Medium. It is about the whole table.
- Our row is called "SGit Send, with our other tools": it counts the newsroom's demos and a page of our team. "Proton Drive" does not count the other products of Proton, and "Bitwarden Send" not those of Bitwarden
- Either give each of them "with its other tools" as well, or put into our row only what is at send.sgit.ai

**8. MCP stands in the circle and not in the table.** Low. The text names it first under "Agents". The table has A2A and not MCP, and does not say why. One sentence would do.

## Right, or fair

- **Volta Notes, "Open": empty is right.** Its page says: "We're working on publishing the source code publicly in the near future." Its server for MCP is open (MIT, on npm), so an open circle could be argued too
- **passwd.page, "Agents" and "Open": full, both right.** "An MCP tool server (share_secret, share_file, retrieve_secret), a CLI, and a REST API", and "One Go binary, embeds the entire frontend." I could not open its repository from here
- **A2A, "Agents" and "Open": right.** Apache 2.0, under the Linux Foundation. "It has files, and cards that say who an agent is and that can be signed" is what the specification says: cards "MAY be digitally signed"
- **MCP and A2A in one sentence each:** as they say it themselves: "MCP connects an agent to tools, APIs, and data. A2A connects it to other agents."
- **Docusign, "Agents": a circle is right.** Its home page has "Agents" as a product and "MCP Connectors". Whether it is a main thing by now is for somebody who knows it better

## What they do better than we do

Said here because the article asks for it. passwd.page and Volta Notes give an agent a tool that is there after one line in a settings file. passwd.page can take a file for the agent "without ever reading it into context". With ours, an agent gets a folder of code, checks four numbers and runs a program. And both can open a secret once and then delete it: our picture cannot do that, because nobody can take back a picture.

## What I would not dare to repeat to a customer

**"If we stop tomorrow, a picture that you have still has everything in it."** It is true for a picture that whoever has it can open. A picture for one person also needs the key, which is in one browser. One of two halves needs the other. A secret in a picture ends after 7 days unless somebody chose another time, and then our page and our program do not open it. And somebody has to keep a copy of the reader. The code is open, so all of that can be solved, but not by a customer alone.

## Not checked

The other six circles. WeTransfer, whose page did not load here. Tresorit and Proton Drive for agents: their home pages say nothing about it that I found, and I looked no further. Keybase and Delta Chat have bots, which is near to this circle, and I leave it to whoever takes them. Nothing was bought, tested or signed up for.
