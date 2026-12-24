# #385 hand-in three: one box, with Google inside it

Branch `send-385-c` of SGit-AI/SGit-AI__Website__Send: one commit (a560964) on `send-44-google` (7457ea5).

## Presses and seconds (test server, three runs each, the same fast local server for both)

| | Before (75cd970) | After |
|---|---|---|
| A file, phone | 3 presses, 2 pages, 1.7 to 1.8 s | 2 presses, 1 page, 1.0 to 1.1 s |
| A file, computer | 3 presses, 2 pages, 1.8 to 1.9 s | 2 presses, 1 page, 1.1 to 1.2 s |
| A password, phone | 3 presses, 2 pages, 2.7 to 3.3 s | 2 presses, 1 page, 2.4 to 2.9 s |
| A password, computer | 3 presses, 2 pages, 3.0 to 3.3 s | 2 presses, 1 page, 2.6 to 2.8 s |
| The home page itself, to its load | 0.14 to 0.25 s | 0.17 to 0.25 s |

The home page loads the code that sends only at the first touch, so its first screen is as light as before (one file more: policy.js).

The numbers of hand-in two ("about a second slower") were partly wrong: the local test server rewrote each page with a slow pattern, which delayed every page by about half a second. It is fixed in this branch, and the table above uses the fixed server for both.

## Pictures

`390-*`, `1180-*`, `1280-*`: 1 start, 2 a file, 3 a secret, 4 the picture made, 5 a link pasted. `google-*`: from the pretend Google, start, a file, signed in, the link.
