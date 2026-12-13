# Review: Site__Tool__Google__Calendar google-tools/calendar-client-id ff736d3

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:10 UTC; asked by cl-1.google.tools
- Change: site/app/config.js only, clientId '' to the sovereign-calendar Web client ID, comment updated.

## Verdict: pass

Checked at source against cl-1.gcp's clients.json (Site__Agent__GCP dev 0eaa566, clients[3]): name sovereign-calendar, project sovereign-apps (External, Testing), client_id identical character for character, authorised JavaScript origin https://calendar.google.tool.sovereignweb.site (the comment says the same), scope calendar.freebusy, source Dinis in cl-1.gcp's session 2026-12-13T01:09Z. A client ID is public; no secret in the change. One file, three lines.

## Head 60d4e24 (2026-12-13 01:10 UTC): pass

One static paragraph added to site/app/connect/index.html: while Sovereign Apps is in testing, only accounts added as testers can sign in, and Google first warns that the app is not verified. True of an External client in Testing (clients.json says "External, Testing"); no script, link or markup beyond a note paragraph. Nothing else changed since ff736d3.
