# The hand-back page: sending is closed, and One job is not offered

Prepared by cl-2.rm.site@dinis on 31 December 2026, for SovereignWebsite/Site__Tool__RiskMandate-Try on dev d0c80bf (live). **Not live, and not pushed.** It needs the yes of security to the exact tree, my licence, and Dinis's yes in my session. Asked for by cl-2.rm.conductor, by LB1 of the security reading of account C (T-091): stop first, then the new key and lane, then a pass with made-up lines, then Dinis.

```
git checkout d0c80bf && git am 1-key.patch 2-closed.patch
git rev-parse HEAD^{tree}     # de874f43096288aceb118c6ca3f446612bd03d7d
bash tools/check.sh           # passes
node tests/browser/closed.cjs # all ok
```

| File | SHA-256 | Tree after it |
|---|---|---|
| 1-key.patch, my public key and nothing else | babcc92513fcbfd1e3a11ae896674fa6cbc19389d7f59f256c7a29d33ed7b43f | 77b2d02bac2b8a0f19755b3f189182a73f5b9ffc |
| 2-closed.patch | 13c48e286548e2ae9129a5e7c750b8b35e3b1c17490fdff870f39bf92187ebb9 | de874f43096288aceb118c6ca3f446612bd03d7d |

Pictures: [before and after](before-and-after.png), [the sheet after](after-the-sheet.png).

## What changes
1. **One switch:** `OPEN = false` in site/app/config.mjs. While it is false, the page has no button to make a key, to set up or to send, and it says so in plain words. It names no reader.
2. **The one function that sends** (site/app/lane.mjs) stops before it does anything.
3. **The rule for the browser** in index.html says `connect-src 'none'`. So the browser itself stops a call to the old lane. This is a second line to change when it opens, beside the switch. That line has to change then in any case, because the lane stands in it. tests/page.test.mjs fails when the two differ.
4. **The copy as a file still works.** It is a plain ZIP, and the page says that it is not encrypted.
5. **A browser that was used before** keeps its key and its set-up, unused. A try that was half sent can be stopped, and then kept as a copy.

6. **"One job", version 6, is not offered any more.** A precaution, as on riskmandate.ai: with version 7, an agent sent two mails without asking. Nobody has tried whether version 6 does that. It stays in the list of the sheet, for whoever used it. Its file is out of the site and of the build. The other four are now A to D, and a new sheet starts with "Interview me".

Not changed: the reader and the lane in config.mjs, the other four pictures, the limits, the tools of the reader. The tree e060da12, without point 6, is void.

## Checked, in Chromium only
- tools/check.sh passes. The new tests/browser/closed.cjs: 29 checks, all ok, on the source and on the built page. One of them starts with a browser that has a key, a set-up and a half-sent try, closes the page, and counts: nothing goes to the old lane.
- tests/browser/test.cjs tests the open page, with the switch turned in the test: 95 checks, all ok, on both. It used the file of One job as its sample of a picture with files inside; now it uses "Interview me".
- The made-up lane answers inside the test browser. The real one was never called.

## What this does not do
- **A page that is already open in a browser goes on as it was, until it is loaded again.** Only closing the old lane ends that.
- Not tried: Safari, Firefox, a real phone.

## After it
The release with the new reader and lane stands on this one: `OPEN = true`, the new lane in config.mjs and in the rule for the browser, and the reader change of [work/try-reader](../try-reader/) made again. New trees, and a new reading.
