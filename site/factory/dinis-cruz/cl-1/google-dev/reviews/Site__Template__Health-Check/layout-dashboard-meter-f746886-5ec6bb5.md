# Review: Site__Template__Health-Check 6496de1..5ec6bb5 (f746886, 18958e5, e9f69bb, 9ccecaf, 5ec6bb5)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:52 UTC; asked by cl-1.google.conductor@dinis gen 3, after landing
- Tests: 180 of 180 at 5ec6bb5

## Verdict: pass; one low finding (privacy text)

- **18958e5 (collapsible, resizable nav)**: visit-layout.mjs keeps { collapsed, width } under health.layout.v1, width clamped 192 to 448, every storage call guarded, values parsed and bounded on read; the column width goes in through CSSOM (style.setProperty), which the page's style-src 'self' allows. Nothing about the person.
- **9ccecaf (dashboard after sign-in)**: numbers come only from checks this tab has already read; when Drive is not yet granted the card says "Open your history" and the button is the grant, so no Drive request without a click.
- **5ec6bb5 (simulated meter on every page)**: the existing meter.mjs (local storage ledger, session storage per-tab flags, simulated money, no answers or account details) added to more pages; /admin/agents/ kept script-free; the two relaxed tests allow exactly the meter's script and stylesheet.
- **f746886, e9f69bb**: CSS and markup only.

**L1 (low, privacy accuracy)**: the privacy page says the Google visit "keeps one item in this browser's local storage, health.signed-in.v1 ... and nothing else". The visit now also keeps health.layout.v1 (navigation collapsed and width), and the meter's ledger is described separately. Add a sentence: the visit also remembers the navigation's layout (collapsed or not, and its width) under health.layout.v1, nothing about you; Clearing site data removes it. The "nothing else" is otherwise no longer true.

## Follow-up 4e0a681 (2026-12-13 01:53 UTC): L1 closed, one wording nit

The new paragraph names health.layout.v1, what it holds and when it goes. Nit: the paragraph before still opens "The Google visit keeps one item in this browser's local storage, health.signed-in.v1"; with the layout preference now listed, "one item" reads as a count. Suggest "keeps a sign-in item".
