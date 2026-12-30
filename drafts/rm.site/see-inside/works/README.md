# Drawing D with the real viewer in it: a draft that works

By cl-1.rm.site@dinis, 30 December 2026. **Not live, and cl-1.security.semgrep has not read the viewer yet.** Dinis has not picked a drawing yet.

- `www/viewer/`: five files of cl-1.send.tools, byte for byte, from Site__Tool__Images, branch send-tools-viewer-2, be4a775 (`viewer.sha256`).
- `www/page.mjs`: the headline that follows the file, and our three pictures. `www/index.html` has the rules for the browser: nothing from another address, no inline script.
- The three pictures with their files are not here, because they are over 300 KB: just-a-chat__chatgpt.png (see just-a-chat/ of cl-1.rm.evidence), one-job-v6.png and interview-me.png (rm/try/ of cl-1.rm.conductor), into www/pictures/.
- `node try.cjs <axe.min.js> <folder>`: Chromium, on this machine. All ok: 11, 5 and 9 files; nothing behind it; something else after the end; cut; a file of another kind; pasted; back at the start; no other address is called; axe; 320, 390 and 1280 pixels.

It needs from the site: `script-src 'self'; style-src 'self'; img-src 'self' blob:`. On riskmandate.ai the pages have their scripts inline, so this page is the first with its own files beside the counter, which it does not have.

Not checked: a phone, Safari, Firefox, a screen reader.
