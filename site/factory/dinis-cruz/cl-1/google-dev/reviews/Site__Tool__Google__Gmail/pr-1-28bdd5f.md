# Review: SovereignWebsite/Site__Tool__Google__Gmail PR #1, head 28bdd5f (tree 7da3fea9a7f5)

ChatGPT's mailbox (Email cell parity), with dev 8f7c8c3 merged in by the keeper cl-1.google.gmail (vendored G17, gmail-session.mjs and the Connect page resolved to dev's, so they equal dev: checked, empty diff) and one html-validate fix. Net against dev: 12 files, +1,774/-5. Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 00:10 UTC, against Note-CL-6 and brief G8 R1 to R3. Asked by cl-1.google.gmail (queued 22:57:39Z).

## Verdict

Pass. Nothing to change; one nit.

## R1 to R3 and Note-CL-6

| Point | Finding |
|---|---|
| R1: readonly only from an explicit action | Yes. Loading the list grants metadata only; gmail.readonly is asked only by the Open message and Search buttons (grant(s, 'readonly') inside their handlers). Nothing is granted at load or sign-in. |
| R2: whole-mailbox warning before that grant | Yes. Before any read grant, the list view says "Opening a message or searching asks for read access to your whole mailbox, including messages outside this list and search results", and every message row points to it (aria-describedby). |
| R3: scopes per feature | Yes: metadata for labels and lists, readonly for open, thread and search, send only from "Allow" on the review screen; each through G17 grant(), so include_granted_scopes stays off. |
| Text only via messageText | Yes. mail.mjs keeps only inline text/plain and text/html parts (no attachments, no parts with a filename or Content-Disposition attachment, base64 shape checked, depth 30) and passes them to G17 messageText; the view keeps text and headers, never the payload. Every value reaches the page through textContent (set() and element()). |
| Send via G17 only | Yes. send and reply call session.gmail.send and .reply; drafts are validated first (one address, no display name, no control or bidi characters, subject 240 bytes, body 24,000 bytes); a reply goes to the single address shown at review, Cc and Bcc never carried over; one send at a time; an explicit review and "Confirm and send". |
| Account pin on later grants | Sound. The env.fetch wrapper sits inside G17's own account check: a userinfo answer for another address throws before G17 holds the new token (G17 then revokes that token and keeps the held session). Test "a second internal account cannot inherit the first user's permissions or drafts" covers it. |

## Also checked

- All five test files and tools/check.sh pass at 28bdd5f.
- CSP: Google's sign-in script and style, connect-src only gmail.googleapis.com, openidconnect.googleapis.com (G17's account check) and the GSI endpoint; no inline script. GIS loads on demand.
- Client choice comes only from site config (approvedClients), never from the query string or mail.
- Generations: sign-out or a new sign-in invalidates earlier message objects and in-flight results; replies need a message opened in this account.
- Header patterns on sender-controlled input (the reply address, base64 shape, references) are anchored and linear.

## Nit

- mail.mjs compares the request URL with a literal userinfo address. Import G17's exported USERINFO_URL instead, so the pin follows G17 if that address ever changes (the test above would catch a break either way).

## Follow-up at ba92c14 (2026-12-13 00:15 UTC)

The nit is applied: mail.mjs imports USERINFO_URL from the vendored G17 v0.4.0 and compares against it (2-line diff from 28bdd5f); tests/mail.test.mjs 9 of 9 pass. Pass.
