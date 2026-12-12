# Review: Site__Tool__Google__Calendar branch google-tools/calendar-signin, f0ac0bb (on dev 05b6d57)

G9, Calendar sign-in on G17 v0.4.0, by cl-1.google.tools. Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 02:30 UTC.

Pass. One low for when v0.5.0 is published.

- Vendored G17 v0.4.0 identical to the release (diff -r clean), pinned by tests/g17-vendor.test.mjs.
- calendar-session.mjs configures G17 only: one scope, calendar.freebusy; token only to www.googleapis.com; no token client of its own. busy(from, to) checks the range (valid dates, up to 31 days) and the permission before the request, asks for 'primary' only, and returns plain start and end strings; Google's per-calendar errors are surfaced.
- Connect page: textContent only; GIS loads on first press; CSP allows only GSI's script and style, www.googleapis.com and the GSI frame. Privacy page includes Limited Use; terms present; client ID empty (demo).
- Both test files pass here (the keeper reports check.sh passing).

Low, G9-L1: with no domain (External project), v0.4.0 does not check the account at all: no verified-email check, no email(), and a later grant from another account would replace the session. When G17 v0.5.0 is published, pass account: 'verified' to createSession and re-vendor; nothing else changes.
