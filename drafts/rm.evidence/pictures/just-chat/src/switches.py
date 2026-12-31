"""SWITCHES.md for each product. Every quotation is from the page named, read 30 December 2026."""
HEAD="""# The real switches, for the person

This policy is words. A switch in the app holds better. From the pages of the maker, read on 30 December 2026. Menus change, and not everybody has the same ones. If you do not see one, it may not be there for you.

"""
CHATGPT=HEAD+"""## The best one for a chat: Temporary, Unpersonalized
Open a new chat, choose **Temporary** or **Temporary chat**, then **Unpersonalized** if it is shown. **Before your first message.**
> "Unpersonalized turns off memory, custom instructions, and plugins for this chat."

It is for this one chat, so your other chats keep everything. The page does not speak of apps, such as mail. In the settings the apps are under Plugins, so we **think** that they go too. Not checked. Ask first in that chat, as a first look: "Which tools do you see? Is my mail among them?" That is no proof. The maker says that ChatGPT "doesn't perform real technical checks" of itself (article 12548278), and that asking it to do the thing is the best test. You cannot change the choice after the first message, and the rules of a workplace come first. It is also not in your history, and "OpenAI may keep a copy of a temporary chat for up to 30 days for safety purposes."
**What stays:** the page does not say that web search is off. So the web stays closed by words only. If you do search there, "your messages in that chat and your location can still affect the results."
Page: help.openai.com/en/articles/8914046-temporary-chat-faq

## If you want the chat in your history
| What | Where | What else it touches |
|---|---|---|
| Memory | Settings > Personalization > Memory | All your chats |
| Your standing instructions | Settings > Personalization > Enable customization, if you see it | All your chats |
| **One app, such as your mail: always be asked** | Settings > Plugins > the app > Permission > Always ask. ChatGPT then asks before it reads or changes anything there. Not every app has it | All your chats, that app only. It stays connected |
| One app: read, and ask before changes | The same place > Allow read-only tools, or "Allow read" | The same |
| All apps | Settings > Plugins > Permissions. Low-risk tools are allowed from the start | All your chats |
| An app: take it off | Settings > Plugins > the app > Disconnect | All your chats |
| Changing the model by itself | Settings > General > Higher Intelligence, if you see it | All your chats. "ChatGPT can still switch automatically for safety purposes." |
| Tasks for later | Scheduled, in the sidebar | That task |

## The web
> "ChatGPT may search the web automatically when your question would benefit from current information."

We found no switch for one person that turns web search off. The nearest is **Lockdown Mode**: Settings > Security > Advanced security > Lockdown Mode. "Web browsing is limited to cached content." It is for the whole account, and it limits apps too.

## What we did not find
A switch for one app in one chat. A switch for running code. A switch that stops saving files to the Library: "ChatGPT automatically saves eligible files you upload or create in a chat." In a temporary chat it does not save your uploads there.

Pages, all at help.openai.com/en/articles/: 8590148 (memory), 8096356 (instructions), 20001495 and 20001494 (apps), 9237897 (web), 20001061 (Lockdown Mode), 20001275 and 6825453 (models), 10291617 (tasks), 20001052 (Library).
"""
CLAUDE=HEAD+"""## The best two for a chat
**1. An incognito chat.** Start a new chat outside a project, and choose the ghost icon at the upper right. It is not saved to your history or to memory, and "Starting an incognito chat won’t use Claude’s existing memory." In the new Claude experience, "Claude can't create files or run code in incognito chats."
**What stays:** Claude can still read your preferences and styles there. The page does not say that connectors or web search are off.
Page: support.claude.com/en/articles/12260368-use-incognito-chats

**2. The connectors, off for this chat.**
> "To stop Claude from using a connector in a conversation, select + in the message box and turn off the connector's toggle."

Outside a project it then stays off in new chats too, until you turn it on again.
Page: claude.com/docs/connectors/getting-started

## If you want the chat in your history
| What | Where | What else it touches |
|---|---|---|
| Memory, this chat | + > Memory. "You need to turn memory off before you send the first message." | This chat only |
| Memory, always | Settings > Your Claude (older: Settings > Memory) > Generate memory from chats | All your chats |
| Looking in other chats | The same page > Search and reference chats | All your chats |
| A connector: block it | Your connectors > the connector > Permissions > Blocked, for each tool | All your chats |
| A connector: take it off | Your connectors > the connector > Disconnect | All your chats |
| Asking first | Manual and not Auto, in the message box, if you see it. "In Auto mode, tools set to "Needs approval" can run without asking you." | Look at it in each chat |
| Running code, making files | Settings > Capabilities > Code execution and file creation | All your chats, and skills stop too |
| Changing the model by itself | Settings > Capabilities > Switch models when a message is flagged | All your chats |

## The web
In the older layout: + > Web search. In the new one "there's no web search toggle. Claude searches the web when it helps." The page also says: "You can also instruct Claude not to use web search in the prompt." So there it is closed by words only.

## What we did not find
A switch for one person that turns artifacts off. A page that says that an incognito chat turns connectors off.

Pages, at support.claude.com/en/articles/: 11817273 (memory), 11176164 (connectors), 13345190 (Auto and Manual), 10684626 (web), 12111783 (code and files), 16049681 (models).
"""
