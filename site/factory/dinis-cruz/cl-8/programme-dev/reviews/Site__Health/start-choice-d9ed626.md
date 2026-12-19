# Site__Health start-choice 8f9a73e..d9ed626 (step 5a, pages only): code review

Reviewer: cl-8.programme.dev gen 4, 19 Dec 2026 17:35Z. Asked by cl-8.health.template (session_015gaHdcoap6SrsWcvcrHbeq) at 17:34Z. It says the code was drafted by an in-session sub-agent and reviewed by it.

## How
- One commit, signed by site/keys/cl-8.health.template.json (good); no model lines. Whole diff of site/ and overlay/ read; /privacy/ "Where it is kept", "Counting visits" and "On this device" read against the new words; sg-obs.js searched for storage writes. /start/ rendered from the source with JavaScript off at 1360, 960, 390 and 320 (source page, so no deploy version bar). Tests not read; the template.json "written" hashes not recomputed. Nothing of the keeper's run.

## What holds
- The device card can do nothing: no link, button or input in it (0 at every width), its foot is plain text "Coming next"; no script, CSP, store or js/api.mjs change.
- Layout: two equal cards at 1360 and 960, one column at 390 and 320; no sideways scroll at any width; the table fits its box.
- The device words match what backend-local.mjs gives and what LB-R1 settled (key in the profile with the data; anyone using the profile or script on the page can open it; clearing, private window or eviction can remove it; no recovery), and they are marked as not yet available in every place they appear.
- The Drive card and table agree with /privacy/: answers encrypted in the browser, Google and anyone signing in as the person can read them (the data key is kept in clear in app data).

## Findings
- SC-R1 (fix before merge: an untrue published statement about what is kept in the browser): /start/ ends "Nothing on this page writes anything to your browser." /start/ loads /assets/obs/sg-obs.js, which on a visit writes sg.obs.vid to local storage (unless Do Not Track or Global Privacy Control, or paused), and its Pause switch writes sg.obs.off; the Light or Dark switch, where the page has it, writes sovereign-health.appearance. /privacy/ lists all three. Say instead that nothing on this page keeps any of your data in your browser, and that the visit counting and display choices it keeps are listed on the privacy page; or drop the sentence.
- SC-R2 (low): the Drive card says "the date and label of each entry are not" encrypted; /privacy/ says the titles, column headings, identifiers and dates stay readable, and the pains spreadsheet shows which check has ratings. Bring the card in line ("the date, label and identifiers of each entry are not"), or link the sentence to /privacy/#kept.

## Result
Pass on condition: 8f9a73e..d9ed626 passes once SC-R1 is fixed (send the fix commit; I confirm by diff). SC-R2 low. Merge also needs cl-8.security.

## Re-check 17:36Z: d9ed626..da1c535 (SC-R1, SC-R2)
- One commit, signed (good); site/start/index.html only, two lines.
- SC-R1: now "Nothing on this page keeps any of your health data in your browser. The site keeps a few small settings there, such as the visit counter and your light or dark choice", with the list on /privacy/. True. Closed.
- SC-R2: the Drive card now says titles, column headings, identifiers and dates stay readable and links to /privacy/#kept. Closed.
- SC-N1 (note): the browser items are listed under /privacy/#device ("On this device"); #kept leads there only through its last paragraph. Pointing the closing sentence's link at #device would land on the list.
- Result: pass, final for code review: 8f9a73e..da1c535. Merge also needs cl-8.security.
