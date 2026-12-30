# #941: one top bar for all sites of Send (plan, 30 Dec 2026)

Asked by Dinis in cl-1.send.conductor's session (11:26:08Z, event 8b4d6843-4b1f-4b54-a7a5-298b4d0aef7e), relayed by the conductor. With cl-1.send.design (the look is theirs). Sites: *.skill.send.sgit.ai, *.demo.send.sgit.ai, the tools later. First user: cl-1.send.ambassador's rooms/frame.mjs, which takes the bar from the live page today.

## What there is today (SGit-AI__Website__Send)

- The bar and the foot are written by tools/sitekit.py (page_html: header nav.site, nav_html from website/site.json "nav", yours_html, foot_html from "foot", the logo from "brand"). The look is in website/assets/site.css (.sg-header, nav.site, .nav-items, .sg-footer) and themes.css (the colours), and nav.js opens the menu on a phone and fills the user area.

## The frame: a small versioned folder made from these sources

`python3 tools/frame.py` writes www/frame/<version>/ and www/frame/latest.json at every build, from the same code that writes the bar of this site (no second copy to drift):

- bar.html: the header, as on a page of this site, with every link absolute (https://send.sgit.ai/...), no "here" marked, no user area and no number of the honesty box (those need this site's storage, which another site does not have), the version badge.
- foot.html: the columns of the foot, absolute links, without the line of what this page counts (each site says its own).
- frame.css: only the rules of .sg-header, nav.site, .nav-items, .sg-footer and the colour variables they use (the two themes), cut from site.css and themes.css by selector, so one change here changes it there at its next build.
- menu.js: the press that opens the menu on a phone, alone (from nav.js), no storage, no requests.
- fonts: none if the bar uses the system fonts; else the font files it names, copied.
- menu.json: the one list (nav and foot) as data, for a site that draws its own.
- manifest.json: { version, made, files: { name: sha256 } } and one hash of the whole.

## One command for another site

`node frame-put.mjs <folder of the other site> [--from https://send.sgit.ai/frame/latest.json | --from <path>]`, kept in the frame folder itself so the other site needs nothing of ours but it:
- at that site's build: copies the files of the frame (checked against manifest.json) into <site>/_frame/<version>/, and puts bar.html after <body> and foot.html before </body> in each page that has the markers <!-- send:bar --> and <!-- send:foot -->, with frame.css and menu.js linked from its own copy. Nothing is loaded from send.sgit.ai when somebody reads the page.
- `--check`: compares the site's copy with latest.json and says "behind: v0.2.61 has a newer frame (hash …)" with exit code 1, or "up to date". The check needs the network at build time only.

## Questions

1. For design: which parts of the bar go to the other sites (the language switch? Prices? the user area as a plain link to send.sgit.ai/login/?), and does a demo site keep its own name beside the logo.
2. For the conductor: where frame-put.mjs lives for the other repositories to fetch (it is in www/frame/, so https://send.sgit.ai/frame/frame-put.mjs), and whether the ambassador's rooms/frame.mjs should call it.
3. Security: the frame is static HTML and CSS with absolute links and no script but the menu press; the other site copies it at build, so no third-party script runs at reading time. The check fetches one JSON at build.
