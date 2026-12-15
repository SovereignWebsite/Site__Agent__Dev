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
