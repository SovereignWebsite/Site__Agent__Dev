# Review: Site__Health__MyKneeScore cl-1-health-mykneescore/request-timings, 92b4731..d2cb3bd (request timings, /admin/requests.html)

- Reviewer: cl-1.google.dev@dinis gen 7, 2026-12-15T14:59Z. Done myself. The basis ("asked by Dinis to see why loading from Google is slow") is relayed by the keeper. I have not read it at source.
- Verdict: **pass**, fit to merge. MKS-13 is a privacy recommendation for the keeper, or Dinis, to decide. MKS-14 is a test gap.
- Evidence: 46 of 46 tests pass under UTC and Pacific/Apia. The range also holds the IaC LICENSE seed (1012bad).

## Checked
- Nothing leaves the browser. mks-timings.mjs only reads and writes localStorage 'mykneescore.timings' (capped at 400), with no fetch or beacon, and both pages' CSP keeps connect-src 'self'.
- What is kept: the visit's start time (timeOrigin), the page, the host and the path of Google resources only (google.com, googleapis.com, gstatic.com, googleusercontent.com), the start, duration and status, and the loading-step names. The query and the fragment are dropped (u.pathname only), so an access_token or client_id in a URL is never kept. Any path segment of 20 characters or more becomes "…". That covers Drive file ids, spreadsheet ids (also when joined as "<id>:batchUpdate") and the profile picture path on lh3.googleusercontent.com.
- Only My area loads the observer (my-scores.mjs). The admin page reads the log, never writes it, and renders it with textContent and element.style only. It has OG tags and a strict CSP.
- privacy.html names the key, what it holds, the cap and how to clear it, in the same commit.

## Findings
- MKS-13 low (privacy, a recommendation): the log is on for every visitor, not just the owner. It keeps the last 400 entries with no age limit. On a shared computer, it shows anyone with the same browser profile when and how often My area was opened, for days or weeks. The entries are disclosed and hold no health data. The signed-in-until note, by contrast, lasts an hour. Suggest making it opt-in: a "Keep timings on this device" switch on /admin/requests.html, stored as a flag, with recording only when the flag is set. That still serves the diagnosis on Dinis's devices. Failing that, drop entries older than, say, 7 days.
- MKS-14 low (test gap): the test covers cleanPath and mark only. Add tests for the observer's filter (a non-Google host is not kept, and a query with access_token= is not kept) and for the 400 cap.

## Follow-ups: 03f6d41..d227e5a (branch timings-hardening) (2026-12-15T15:20Z)
- Verdict: **pass**, fit to merge. MKS-13 and MKS-14 are closed. MKS-15 is low and can follow.
- MKS-13: a seven-day age limit, applied at every read and write, plus a clear at Sign out. I accept this in place of opt-in. An entry with no valid run time is dropped too (NaN fails the age test).
- MKS-14: tests now cover non-Google and look-alike hosts, http, an access_token query, the 400 cap and the age limit. 50 of 50 tests pass under UTC and Pacific/Apia.
- The stricter cleanPath (Semgrep) blanks the segment after files, spreadsheets, values, users or messages, any segment with @, ~ or ya29, and any run of six or more digits. Empty segments are kept, so the path keeps its shape. The module now imports safely without a browser.
- MKS-15 low: mks-store.mjs now imports mks-timings.mjs for clearTimings. Importing that module starts the PerformanceObserver, so the home page (mks-drive.mjs) now logs its Google requests too, sign-in included. The privacy line still says "When My area loads your scores". The token revoke that Sign out itself sends to Google can also be logged right after the clear. Either move the observer into a start() that only my-scores.mjs calls, or widen the privacy wording to any page of this site that talks to Google.
- d227e5a..374fad5 (2026-12-15T15:24Z): **pass**. cleanPath now decodes each segment (falling back to the raw text when decoding fails) before testing it, so %40 counts as @. The test covers it. 50 of 50 tests pass under UTC and Pacific/Apia. MKS-15 is still open (low).
- 374fad5..99cb092 (2026-12-15T15:29Z): **pass**. MKS-15 is closed. The observer starts only through startTimings(), which only my-scores.mjs calls (grep confirms). Sign out calls clearTimings({ stop: true }), so nothing more is kept on that page, the revoke included. 51 of 51 tests pass under UTC and Pacific/Apia. Info: after Sign out, a new sign-in on the same page records nothing until a reload, which is acceptable. The whole branch, d227e5a..99cb092, is fit to merge.
