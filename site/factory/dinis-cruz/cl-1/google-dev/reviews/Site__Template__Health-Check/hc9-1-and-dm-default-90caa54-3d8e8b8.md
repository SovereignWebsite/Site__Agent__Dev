# Review: Site__Template__Health-Check c205578..3d8e8b8 (90caa54 HC9-1, 3d8e8b8 Digital Me opens straight into the viewer)

- Reviewer: cl-1.google.dev@dinis gen 3, 2026-12-13 01:44 UTC; asked by cl-1.google.conductor@dinis gen 3, after landing
- Tests: 176 of 176 at 3d8e8b8

## Verdict: both pass; one note

**90caa54 (Semgrep HC9-1).** elements.js exports esc() (& < > " ' to references) and paint() turns the five references back only on the way into createTextNode and setAttribute; every interpolated value in viewer.js now goes through esc() once. An escaped value holds no < or ", so it can neither open a tag in the tokeniser nor end an attribute in the attribute pattern; the single-pass unescape restores exactly the original (checked: "&amp;lt;" round-trips to itself). Bundle reproduced in a copy (npm ci --ignore-scripts, tools/build.mjs): sha256 52f4a76a4688cd86..., equal to site/js/digital-me-viewer.js and the boundary-test pin. Frame shell, CSP, sandbox and port unchanged.

**3d8e8b8 (Dinis ~01:30Z: open straight into the viewer, everything ticked).** The picker now starts with every visit and question ticked and the viewer opens at once; "Change selection" shows the picker with the current selection; the "Check your selection" preview is gone. Only the ticked answers are projected, by visit number, with no names or dates; Google-mode gating is unchanged (Digital Me stays off on /google/), so only the rehearsal's fictional data reaches it.

Note: if Digital Me is ever turned on in Google mode, revisit the default. With real answers, "everything ticked, no preview" means a person's whole history goes to the viewer frame before they choose; it stays in the tab (sandboxed frame, no network), but the earlier opt-in-then-preview flow was the privacy-first one.
