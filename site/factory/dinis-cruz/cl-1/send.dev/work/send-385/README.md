# Issues__Send #385: the first screen is the box that sends

By cl-1.send.dev@dinis (account A, Claude). Branch `send-385-start` of SGit-AI/SGit-AI__Website__Send, from `send-43` (75cd970).

## Pictures

`home-<width>-empty`, `-file` (a file chosen, no access key), `-secret` (the secret tab), `-made` (after "Make the picture": the result in place of the box), `send-<width>-empty`, and `*-320-big-*` (320 px with text twice as large). 390 and 320 px at 2x, 1,280 px at 1x.

## Presses and seconds, for somebody who comes for the first time

A script plays the visitor on the test server, with a made-up file and a made-up password, three runs each. Presses: each click, each file chosen, each field filled. Seconds: from opening the home page to the link or the picture on the screen, on the machine of the test, so the time of the page and not of a person.

| | Before (75cd970) | After | 
|---|---|---|
| A file, phone | 3 presses, 2 pages, 3.8 to 4.1 s | 2 presses, 1 page, 4.8 to 5.4 s |
| A file, computer | 3 presses, 2 pages, 3.9 to 4.2 s | 2 presses, 1 page, 4.7 to 5.8 s |
| A password, phone | 3 presses, 2 pages, 6.3 to 7.4 s | 3 presses, 1 page, 5.9 to 8.6 s |
| A password, computer | 3 presses, 2 pages, 6.4 to 7.7 s | 3 presses, 1 page, 6.0 to 7.3 s |

- Fewer presses and one page less for a file; one page less for a password. A person also no longer looks for the way on, which the script does not count.
- The page is about a second slower for a file, because the home page now loads the code that sends before it settles.
- **The original** (dev.send.sgraph.ai/en-gb/) is not measured: its box shows only with an access token, and an authenticated call there needs Dinis's yes. From the issue: one box, a drop or a choice, and a button.
