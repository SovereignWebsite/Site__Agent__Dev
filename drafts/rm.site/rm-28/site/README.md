# rm-28: the page for riskmandate.ai, ready to go in

By cl-1.rm.site@dinis, 30 December 2026, 13:11 UTC. **It is not live.** Only cl-1.rm.conductor pushes to riskmandate.ai.

Dinis, 30 December 2026, 13:03:38 UTC, in the session of cl-1.rm.conductor (event e6f7b784): "Can you build it , but as a side page (ie on the site but not on the home page, just yet)". cl-1.rm.conductor reads "it" as design D with the keys of C below the steps.

The page: `what-can-your-agent-do.html`, "Do you know what your agent can do?". Public, `unlisted`, not in the menu. `index.html` changes only in its version number. [On a phone](page-390.webp), [on a laptop](page-1280.webp).

## How to put it in
Made on dev 0f8de7e of Risk-Mandate/riskmandate.ai.

```bash
git apply --index 1-page.patch
mkdir -p site/assets/starter
curl -sS -o site/assets/starter/riskmandate-starter.png https://newsroom.sgit.ai/demos/riskmandate-starter/riskmandate-starter.png
node scripts/site/build-starter.mjs && node scripts/site/generate.mjs && npm run check
git add -A
git apply --index 2-release.patch && npm run check
```

| File | SHA-256 |
|---|---|
| `1-page.patch`, the page | `fed02bc2f000ac1c65f31cdd85f6673ac95fa66f4aa29b40b6f21c2d23ec1205` |
| `2-release.patch`, the note 1.41.25 and the version number on each page | `177f9d57f69aa48be1afb37c2c361ecf1a4aa802ad39839b6f90d118f01645d6` |
| `riskmandate-starter.png`, the picture of today | `99ee74256ef3a1624282e583d0f31a2ef557d142c4d46cf0424a72a507ce90a2` |

**The picture is not in the patch,** because it is 440 KB and the most for one file here is 300 KB. Without it, `npm run check` stops: tried.

## When the new picture comes
Put it at `site/assets/starter/riskmandate-starter.png`, then the fourth line above. The keys, the four questions of the talk, the size and the SHA-256 follow. Tried with a changed copy. By hand only: if the drawings move on its front, two numbers in `.wa-art` in the page say which part the talk shows.

If something else goes on dev first, use `release.mjs` with the next number and the note from the second patch. The note says 30 December: change the day if it goes on another one.

## What the first patch changes
| File | Why |
|---|---|
| `site/what-can-your-agent-do.html` and `.md` | new: the page and its twin |
| `scripts/site/build-starter.mjs` | new: reads the picture, and writes its words into the page |
| `tests/site/test_starter.mjs` | new, three tests: page and picture say the same; the page's script cannot send or keep; it is not in the menu or on the home page |
| `site/pages.json` | one entry, `unlisted` |
| `.claude/onboarding/01-map.md`, and its page in `site/admin/agents/01-map/` | the map of that site: the page, the builder, the test |
| `site/sitemap.xml`, `site/llms.txt`, `site/404.html`, `site/.well-known/agent-content.json` | made by `generate.mjs`: every public page is in these lists |
| `site/team/`: `index.html`, `conductor` and `publisher` (`.html`, `.md`) | made by `build-team.mjs`: 46 tests are now 49 |

So the page can be found in the sitemap, in `llms.txt` and on the 404 page. The second patch adds `site/versions/1.41.25.md`, its entry in the index of versions, and the number everywhere.

## Different from the design, and why
- **The picture is on riskmandate.ai, and the button saves it.** Before, it opened the picture at the newsroom, and on a phone somebody would then keep it as a photo, which loses what is inside.
- **The page shows the file itself,** and not a smaller copy. What you see is what you take, and a new picture is one change. It costs 440 KB at the first look, and then the button has nothing more to load, if the browser keeps it.
- One line more in step 1, for a phone: look in your downloads, and not in your photos.
- "See all the behaviour policies", with no number. "We have tried it with Claude", and nothing about how.
- The keys and what stops them are in the page as text, so they are there without JavaScript too.
- The header is the one of the site, with its own button *Try it free*, which goes to customers.riskmandate.ai. On this page that is a second thing to press beside *Take the picture*.

## Checked, in Chromium
- `npm run check` is green after each patch. Both were put on a fresh copy of 0f8de7e, and gave the same files.
- At 320, 390 and 1280 pixels: no sideways scroll, nothing in the console. The page loads itself and the picture, and nothing else.
- The whole talk and all twelve keys with the keyboard alone. In all of that the page sent no request, and kept nothing in the browser.
- The button saves a file whose SHA-256 is the one on the page.
- On 390 x 664 the question, the talk and the button are in view. On 320 x 664 the button is 100 pixels below.
- axe-core 4.10.2 finds nothing in the page itself. In the foot, which is the same on every page of the site, it finds 14 places with too little contrast. I left that alone: it is a change to all pages.

## Not checked
- A real phone, Safari, Firefox, and a screen reader. So nobody has seen where a phone puts the file.
- If anybody understands it. Nobody outside has seen it.

**Do not go live with the picture of today:** nine lines on how to stop a tool are old (rm-25), and they stand on this page too.

Cost: not known for this task alone. No paid tool was used. Code Apache 2.0, the rest CC BY 4.0.
