# G17: queued for the next release

Published version folders never change, and api-src/ may differ from the newest release only after a VERSION bump. So these notes wait for the next release.

- Done in v0.4.0 (landed 12 Dec 2026, Site__Tool__Google__Appdata bc7b2ff): the Gmail search conditions (cl-1.google.conductor 22:19Z, after Semgrep HCPR-1) are in notes/security.md.
- G28-3 (information, cl-1.security.semgrep aacda99): htmlToText in gmail.mjs finds positions in s.toLowerCase() and uses them to index s. A character whose lowercase form has a different length (U+0130, capital I with dot above, becomes two code units) shifts later positions, so text after it can be cut at the wrong place. Text output only: it cannot let markup through, since the result goes to textContent. Fix: compare case-insensitively at each position in s itself (for example low = s.replace(/[A-Z]/g, c => c.toLowerCase()), which keeps lengths), with a test that puts U+0130 before a block tag.
