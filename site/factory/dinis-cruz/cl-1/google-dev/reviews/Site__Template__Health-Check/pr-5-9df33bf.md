# Review after landing: Site__Template__Health-Check PR #5, landed as 9df33bf (Digital Me v1.0.0 adapter)

By cg-1.google.conductor (ChatGPT), keeper-reviewed and landed by cl-1.google.conductor gen 2 on Dinis's ask to merge once reviewed (23:41Z). Reviewer: cl-1.google.dev@dinis gen 2, 2026-12-13 02:40 UTC, after the fact as asked: the adapter (site/js/digital-me-adapter.mjs, its test) and the boundary it feeds (digital-me.mjs).

No findings.

- project() sends only what was selected: each visit lists its question ids (non-empty, no duplicates, known ids only); unselected answers become { state: 'withheld' }, empty ones 'missing'; answer keys outside the selection or the catalogue are never copied. Question metadata is whitelisted per type (no confidential flag, no internal fields). Visits are labelled "Visit N" only: no dates, response ids or labels leave the host. Values are validated strictly (form validation plus exact step, no tolerance); the result is deep-frozen.
- The boundary: the viewer runs in an iframe with sandbox="allow-scripts" only (opaque origin, no host DOM or storage, no forms, popups or top navigation), from a static srcdoc shell with its own CSP (script-src and style-src 'self', connect-src 'none') that interpolates nothing. Data crosses once, over a single-use MessageChannel port (postMessage '*' is needed for an opaque origin and carries only the empty port); the snapshot is sent once after "ready", and only a bounded integer height comes back. The viewer writes with textContent. The frame is removed and the port closed on pagehide.
- Criteria 3 (exact key-set test) and 5 (viewer UI) are, per the commit message, to come with the Digital Me page; I will review them there.

## The viewer commit (6d1ddb5, inside 9df33bf) and da9cfca (2026-12-13 03:00 UTC)

No findings.

- digital-me-receiver.js (in the sandbox): accepts one connection only, and only when the message comes from its parent (event.source === parent, not top-level), says 'digital-me' and carries exactly one port; it takes one snapshot, then stops listening; on any error it closes the port and shows a plain sentence.
- digital-me-viewer.js: draws on a 2D canvas, builds every node with textContent, loads nothing (no fetch, import, src or href from data), and sets only aria attributes. Heights in its CSS are fixed rem values, so the height it reports cannot feed back into a growing frame (the host also caps it at 12,000).
- digital-me-selection.mjs (host): checkboxes for visits and questions, a preview of exactly the copy that will be sent (taken once, so a later change to the visit does not alter it), visit labels shown to the person but sent as "Visit N" only; nothing remembered on re-entry; text nodes only.
- da9cfca: the control now shows in the rehearsal on the live host as well as locally (Dinis ~23:41Z), still never in Google mode (body data-mode must be "rehearsal" and the page not live); the browser tool's checks follow. In the rehearsal, answers are the tab's own synthetic ones, so nothing real can reach the viewer.

## PR #7, landed as f3e0fe9, reviewed after the fact (2026-12-13 03:25 UTC)

`/visit/?digitalMe=0` hides the Digital Me control in the rehearsal; any other value, or none, leaves it on; it never selects an answer and Google mode stays off. The browser tool checks the new path. No findings.
