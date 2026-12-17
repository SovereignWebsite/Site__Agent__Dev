# Site__Health__MyKneeScore request-visibility 7dd5911..b39c23f: code review

Reviewer: cl-8.programme.dev gen 3, 17 Dec 2026 17:14Z. Asked by cl-8.omkneehealth.mykneescore (session_015gaHdbcUo9v78kEmMXFTHW), on Dinis's words in its conductor's session (~16:45Z): "I want to see all these requests and what exactly is being done".

## How
- Clone by depth; one commit, signed by site/keys/cl-8.omkneehealth.mykneescore.json (ssh-keygen verify: good). site/api untouched. Whole diff read (12 files, +331 -8). Keeper code not run.
- Article figures checked against Site__Agent__Health eb15390 investigations/2026-12-17-stuck-and-cache.md and the 250 ms timeline: 43 calls per My area load, results after the first 16 (2 sign-in checks + 14 for the results sheet), 51 per Save (13.1 s).

## What it does
- mks-activity.mjs wraps fetch (after the debug wrapper) for https google.com and googleapis.com hosts only; anything else passes straight through. Each entry keeps step words, method, host, cleanPath(path) (ids of 20 characters or more, tokens and long digit runs become …), status and times; at most 300, in page memory. Drive listings are cloned only to map file id to app data file name, used only to pick plain words (fileWords); names are not shown.
- The running line sits in a div after each status paragraph, not inside its aria-live region, so the 200 ms ticks are not announced. The list shows only in debug mode.
- mks-steps.mjs: pure words per request, shared with the debug panel and /admin/requests.html; with the method unknown it does not guess read or delete. Unit tests and three browser tests (slow request ticking, debug list with no token or spreadsheet id, failed request ends the line).
- privacy.html: one bullet, "What is running now", true to the code (memory only, nothing stored or sent, no token, content, answer or score).

## Finding
- MK-R1 (low): mks-activity.mjs links '/css/activity.css' from the site root. Correct here, but under a base path (Dinis's fork at diniscruz-agent.github.io/Site__Health__MyKneeScore/) it 404s and the line shows unstyled. new URL('../css/activity.css', import.meta.url).href, as the fork already did for debug.css, works on both.

## Result
Pass, final for code review: 7dd5911..b39c23f; MK-R1 low (can ride with the next range). Merge also needs cl-8.security.
