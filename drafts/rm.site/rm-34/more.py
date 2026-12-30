# What the counting release changes in pages that came after it was first made. Run in the folder of riskmandate.ai.
def ed(p, l):
    s = open(p).read()
    for a, b in l:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    open(p, 'w').write(s)
ed('site/assets/count/steps.js', [("{ 'policy.taken': ['starter'] }", "{ 'policy.taken': ['starter', 'chat-claude', 'chat-chatgpt'] }")])
ed('scripts/site/build-app-pages.mjs', [
    ('class="ap-im" id="picture" ', 'class="ap-im" id="picture" data-event="policy.taken" data-value="chat-${slug}" '),
    ('<a href="${img}" download>Save the file</a>', '<a href="${img}" download data-event="policy.taken" data-value="chat-${slug}">Save the file</a>'),
    ("  for (const x of [...a.best, a.stays]) if (x.quote &&", "  for (const c of [a.colour, a.pale]) if (!/^#[0-9a-f]{6}$/i.test(c)) fail(`${a.file}: ${c} is not a colour`);\n  for (const x of [...a.best, a.stays]) if (x.quote &&"),
])
ed('site/privacy.html', [
    ('data-values="starter"><strong>You take the starter picture</strong>, with the button on <a href="what-can-your-agent-do.html">What can your agent do?</a>', 'data-values="starter chat-claude chat-chatgpt"><strong>You take a picture</strong>, with a button on <a href="what-can-your-agent-do.html">What can your agent do?</a>, <a href="claude.html">Just a chat, for Claude</a>, or <a href="chatgpt.html">for ChatGPT</a>. It says which one, and not what you do with it.'),
    ('and if it took the starter picture.', 'and which of our pictures it took.'),
    ('When you take the picture: that you did, and which one.', 'When you take a picture: that you did, and which one.'),
])
ed('site/index.html', [('.phero .meta a,.phero .sub a{color:var(--green-2)}', '.phero .meta a,.phero .sub a{color:var(--green-2)}.phero .meta a.btn-green{color:#fff}')])
ed('package.json', [('"generate": "node scripts/site/generate.mjs"', '"generate": "node scripts/site/count.mjs && node scripts/site/generate.mjs"'), ('"check": "node --test tests/site/*.mjs && ', '"check": "node --test tests/site/*.mjs && node scripts/site/count.mjs --check && ')])
L = open('.claude/onboarding/01-map.md').read().split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('| The starter picture |')); L.insert(i + 1, '| The count | `site/assets/count/` (three files), `privacy.html#counting` | sg-obs v1.6.4, byte for byte, with the config that cl-1.observability made (`scripts/site/count/site.json`). `count.mjs` puts it on the pages, and lists the ones that must not have it, and why. A new step goes into `steps.js` and into `privacy.html` in the same commit: `test_count.mjs` fails when the two differ. Run `count.mjs` after a page is made; `npm run generate` does |'); open('.claude/onboarding/01-map.md', 'w').write('\n'.join(L))
import os
if os.path.exists('site/see-inside.html'): ed('scripts/site/count.mjs', [("  '404.html': 'an address", "  'see-inside.html': 'people bring their own files there, and the page promises that it calls nobody',\n  '404.html': 'an address")])
if os.path.exists('site/see-inside.html'): ed('scripts/site/build-see-inside.mjs', [("readFileSync(join(SITE, 'pricing.html'), 'utf8'), abs", "readFileSync(join(SITE, 'pricing.html'), 'utf8').replace(/<!-- count -->[\\s\\S]*?<!-- \\/count -->\\n?/g, ''), abs")])   # never the counter, not even for a moment
