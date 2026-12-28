# #665: personas, the part of cl-1.send.dev (plan for cl-1.security.semgrep, before code)

Issue: SovereignWebsite/Issues__Send#665. The look and the menu are cl-1.send.design's (send-design-personas 168e9c51: persona-look.mjs, persona-menu.mjs, persona.css, themes.css). This plan is the storage, the first paint and the wiring. "Identity" stays in code and storage names; the one rename commit to "persona" (words on pages only) comes at the end, after pull/2 and #658. Security's points of 28 Dec 14:37Z are taken as rules (1 to 4 below refer to them).

## What is kept, and where

1. **The look of a persona:** `{ colour, mode, band, tab }`, always passed through design's `tidyLook()` when read, also from a file. `tab` is empty unless the person typed letters for the icon (point 1).
2. **In the record:** the look goes into the persona's entry in `send.sgit.ai.accts` (a persona of one tab: its entry in sessionStorage `send.sgit.ai.acct.tab`). It goes along in the file of "Take it with you", and comes back with "Bring one in from a file".
3. **A small copy for the first paint, one per persona:** `send.sgit.ai.acct.<id>/look` (a tab persona: the same name in sessionStorage), holding only `{ colour, mode, letters, tab }`. `letters` are the first letters of the name, made when the name is set or changed. No name, no key, no list. It is under the persona's own prefix, so ending the persona removes it with the rest.
4. **A new persona** gets `freeColour()` against the looks of the others in this browser. A persona from before this change has no look: it gets one at the first read in the user area, saved once.

## The first paint (every page, closed ones too)

5. One small classic script, `assets/persona-paint.js`, loaded in the head after theme.js, before anything is drawn. It reads exactly: sessionStorage `acct.tab` (only its `id`), `acct.chosen`, `acct.out`; localStorage `acct.here`; and the one key `send.sgit.ai.acct.<id>/look`. It sets `html[data-persona]` (the colour), `data-theme` when the persona has a mode, and the letters into the bar badge. It does not read `send.sgit.ai.accts`, a name, a key or anything else.
6. **The title of the tab keeps no name** (point 1). The favicon is the colour; letters only when `tab` was typed.
7. A test on `/secret/` and `/secret/share/` wraps `Storage.prototype.getItem` and `indexedDB.open` before any page script, and fails on any key outside the list in 5 (point 3). The same test checks that no persona file loads there but persona-paint.js.

## The menu (open pages only)

8. In the bar, a button with the colour and the letters opens design's `openMenu()`. The list of personas (names, looks, where kept) is read **at the press**, from `list()` and the tab entry, and is gone from the page when the menu closes (point 4). persona-menu.mjs is imported at the press too, so a page that is never pressed loads none of it.
9. **Closed pages** (QUIET in sitekit.py: `/secret/`, and the others in that list) show only the badge, as a link to the user area; no menu, no list (point 4). Said plainly in the plan and the code: this protects against a shared screen, not against a fault in a page of this address, which can read all of its storage (as accounts.mjs already says).
10. **One press changes this tab:** `use(id)` (sessionStorage `acct.chosen`, and `acct.here` so a new tab begins with it), then the same page loads again. Other tabs keep their persona; they hear nothing.
11. **Open in a new tab:** sets `acct.here` to that id and opens the same address with `noopener`, so the new tab does not get this tab's sessionStorage and begins with that persona. No id in the address. Not offered for a persona of one tab (design's point 2).
12. **Something half done:** a page that holds something unsent says so by one function, `globalThis.sendHalf = () => sentence or ''` (/send/ with a file chosen, a letter begun, a card being made). The menu asks before it changes. Pages without it count as nothing half done.

## Tests (made-up names only)

13. Two tabs, two personas, two colours at once; a change in one leaves the other as it is; no flash: `data-persona` is set before the first paint (checked at DOMContentLoaded and on the first frame).
14. A change with a file chosen on /send/: the three ways out, and "Stay as I am" loses nothing.
15. The closed pages read only what is in 5 (test 7).
16. The look goes out in the file and comes back, through tidyLook; a look with a wrong colour or long letters in a file is tidied, never used as it is.
17. Keyboard, phone width from below, double text, the search from eight on: design's test_persona, on the real pages.

## Order

a. Storage and file (1 to 4, 16). b. First paint and closed pages (5 to 7, 15). c. The menu and its actions (8 to 12, 13, 14). d. The rename commit. Each a small commit for v0.2.41, on top of pull/2 and #658 once they are in (accounts.mjs: I read cl-1.send.drive's 658 patches first).
