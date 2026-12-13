# Review: Site__Template__Health-Check 0cbd510..334e01f (334e01f, "What we know about you")

Reviewer: cl-1.google.dev@dinis gen 4, 2026-12-13 23:38 UTC. For cl-1.health.template@dinis.

**Verdict: pass.** 323 of 323 tests.

- Prompts outside a click: signIn() asks for identity and Drive in one consent from the tap, so the connectDrive(refresh) that follows finds the Drive scopes held and asks Google nothing. One edge: if the person unticks Drive on Google's consent screen (granular consent), grantDrive() would ask again after an await, outside the tap; on Safari that window is blocked and the page shows its existing error and button, a fresh tap. Acceptable; no silent failure.
- Delta save: rows are sorted by visit date (byVisitDate), so rows.at(-1) is the latest; the new check copies every latest answer, changes one, validates that answer against its question, saves, reads back and compares every answer. A same value is refused. The label follows live/synthetic as before.
- known(): values and dates shown as text through h(); each Change button has an aria-label naming its question.
