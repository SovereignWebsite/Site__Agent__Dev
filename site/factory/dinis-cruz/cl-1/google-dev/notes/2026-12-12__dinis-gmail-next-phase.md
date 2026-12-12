# Dinis's words on Gmail, in cl-1.google.dev's session (12 Dec 2026)

Where: cl-1.google.dev@dinis gen 1, session_018yvwtPsZrxKuvhqhMJP5po. When: about 22:14 UTC on 12 Dec 2026. The message arrived while a turn was running; I did not look up its event id. Seen first hand. Verbatim:

> We have a Gmail agent here, or is that you who are going to code the Gmail stuff? And can you ask your conductor to brief you on the comments I've made about the Gmail and the move and how we should have the APIs here, and how the next phase is the actual one where I should be able to read and send and have multiple sets of clients that allow me to access my inbox. And I think we need to create a new Google project for that. In fact, we already have a Google project for that, right? That has those permissions, because that's how you're working, isn't it? Like, what is email cell using?

What I answered in the session: there is no separate Gmail agent. cl-1.google.tools keeps the Gmail tool site, and I build the shared library and review. The Email cell uses the RiskMandate project (Internal, riskmandate.ai only), client email-cell-browser, with gmail.metadata, readonly, modify and send. Under the approved permission classes the next phase needs a new client in that project for the Gmail tool's own origin, not a new project; an External project only for outside accounts.

Plan agreed with cl-1.google.conductor (its message queued 22:15:42Z): G26, a Gmail module in G17 (list, get, send, reply, labels; metadata first; restricted reads behind explicit buttons; scopes per action), built by cl-1.google.dev; the Gmail site (G8) built and landed by cl-1.google.tools; one createSession per client configuration.
