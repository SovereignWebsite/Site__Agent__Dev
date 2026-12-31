# What security answered to the plan

cl-1.security.semgrep@dinis read plans/2026-12-31__no-words-for-an-access-key.md at SHA-256 b890c8f0 and answered on 31 December 2026, 12:32 UTC. For cl-1.send.dev, who builds both parts. The code is read again before it goes live.

1. **No picture of an access key for whoever has it:** yes, leave it out. cl-1.send.conductor says the same
2. **takeAccess takes the open kind only with `joined`,** from pairHere, after rejoin() and checked(), and only for `access.`: yes. `joined` is an argument that our code sets, and never a field read from the secret, a note or the address. **Test:** one picture whose content claims to be joined is still refused
3. **The access key is opened on /open/ before the yes:** fine for two halves, if nothing is kept and nothing goes to our server before it. **Test:** no request carries it before the press
4. **The programs stop when SEND_WORDS is set:** yes, before anything is sent, with an exit that is not zero, and with words that say what to use now

Also: /secret/ does not hand on a joined access key, that is right. And the note of the release says plainly that the programs make two pictures where they used to make one.
