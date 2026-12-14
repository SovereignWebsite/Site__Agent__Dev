# Review: Site__Template__Health-Check 71e6635 (Select all shares the history; doctor link fit; /activity/)

- Reviewer: cl-1.google.dev@dinis gen 6, 2026-12-14T12:25Z. Detailed probes by a sub-agent in its own clone (fuzz scripts in the scratchpad); I checked HC71-1 at source (doctor-link.mjs:176-181).
- Basis: Dinis's decisions as relayed by the keeper (not read at source).
- Verdict: **pass with nits**. HC71-1 is raised to medium: it is about consent to share health data with a third party.
- Tests: 623 of 623 pass; `api-release check` ok; check.sh passes (/activity/ has full OG and Twitter tags); v0.5 is untouched and latest/ equals v0.6.
- Doctor link: the payload sits in the URL fragment `#d=` (never sent to a server), base64url, not encrypted (disclosed). The 32,000-character limit is counted the same way by the encoder and the decoder; the full URL is about 32,030 characters.
- The decoder is strict:
  - It rejects extra keys, other versions, 61 checks, bad dates and levels, `__proto__` and `constructor` keys, 32,001 characters, a 5 MB string and invalid UTF-8.
  - 20,000 random inputs and every truncation of a good link gave only "Not a valid doctor link". fromHash on 5 MB takes 14 ms.
  - Both 60-check and v0.5 links decode.
- fitPayload: drops the oldest checks first, with their ratings; nothing is left dangling. With 61 or more checks it keeps 59 earlier checks plus the current one, and round-trips exactly. Both sharing screens say "the N most recent of your M earlier checks".
- Activity log: only allow-listed ids (Object.hasOwn), whole-number times and costs. A corrupt value reads as empty, and the page uses textContent only. health.activity.v1 is listed in privacy and in storage.json.

## Findings
- HC71-1 medium (I checked the code), site/js/visit.mjs:1737 against doctor-link.mjs:176-181: the screen says the next screen "shows exactly what the link carries". But describePayload shows only the current check's pains in full. For earlier checks it shows dates and "your ratings for where it hurts in N earlier checks", with no areas, levels or earlier answer values. An old "Lower back pain 8" goes to the doctor without the person having seen it on the confirm screen. Fix: list what each earlier check carries (at least the areas and levels, and the answered questions), or change the promise to what is actually shown and offer a full preview.
- HC71-2 low (in code), visit.mjs:1772 and :1797: history is on by default even when the person ticks a single answer, not only with Select all. The label's count is every earlier row, not what will be included after filtering and the fit (the fit note below shows the real number). Make the history default follow Select all only, and count what goes.
- HC71-3 nit, meter.mjs:83: the cap on write is untested (the cap on read still holds the list to 501). Test each cap alone.
- HC71-4 nit: the activity log is a timed record of health-app use ("Opened Doctor view", "Shared a report"). It is disclosed and can be cleared; worth one line on the privacy page saying it never leaves the browser, if not already there.
- Mutations: the MAX_CHECKS and MAX_CHARS changes are caught only by a wording test, so add value tests. The fit, decoder and allow-list guards are all caught. The prototype check in `plain` survives (harmless with JSON.parse).
