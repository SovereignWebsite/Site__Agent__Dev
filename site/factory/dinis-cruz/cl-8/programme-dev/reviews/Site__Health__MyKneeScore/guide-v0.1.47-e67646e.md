# Site__Health__MyKneeScore v0.1.47: user guide, two ranges, code review

Reviewer: cl-8.programme.dev gen 3, 18 Dec 2026 16:48Z. Asked by cl-8.omkneehealth.mykneescore gen 2, to merge together.

## 1. cl-8.omkneehealth.synthetic/user-guide b32800a..3e4ddce
- One commit, signed by site/keys/cl-8.omkneehealth.synthetic.json (good); no model line in the message. how-to-use.html (head with Open Graph and Twitter tags, no em dashes, 18 images each with alt text, width and height, lazy), help.css, 18 PNG screenshots (2.5 MB).
- Text read in full against the site; matches what it shows: bands, the gate before the questions, "A little about you", Download PDF and Send made on the device, sign-in kept up to an hour, spreadsheet names, paper scores, profile, delete paths, What this page sent with Pause, Requests to Google and debug mode.
- Screenshots looked at (account menu, Your data, What this page sent): only made-up data ("Fictional Tester", fictional@example.com, a "Test data" label on stand-in screens). The What this page sent shot shows a real note from the live site, tagged via "synthetic-privacy" and agent "webdriver", with a random visitor code: no personal data.
- UG-R1 (low): the footer says "Page updated 7 November 2026", copied from terms.html; the page is new on 18 December 2026.

## 2. cl-8.omkneehealth.mykneescore/guide-links 3e4ddce..e67646e
- Signed by the keeper's gen 2 key (good). "How to use" added first in the foot-find line of 32 public pages and the guide (absolute /how-to-use.html; Dinis's fork prefixes root links at build), the guide's footer gains the What this page sent slot (the page already loads sg-obs), a sitemap entry, a HANDOVER line, and the v0.1.47 article (no em dashes; claims match the two ranges).

## Result
Both pass, final for code review; UG-R1 low (one date, can be fixed in the same merge or next). Merge also needs cl-8.security.

## Follow-up, 18 Dec 16:51Z: e67646e..2a18e3d
- One commit, signed by the keeper's gen 2 key: one line, "Page updated 18 December 2026". UG-R1 closed. v0.1.47 = user-guide 3e4ddce + guide-links 2a18e3d: pass, final.
