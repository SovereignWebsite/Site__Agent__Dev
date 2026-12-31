# step.py <the site>: the page with all our pictures (Dinis Cruz, 31 December 2026, event 9c89ad36). It stops when something is not as expected.
import json, os, shutil, sys
from pathlib import Path
W, P = Path(sys.argv[1]), Path(__file__).parent
shutil.copytree(P / 'files', W, dirs_exist_ok=True)
# LEAVE_OUT="one-job claude-in-gmail": a picture that Dinis does not want on the page yet goes, with its files and its name in the counter
out = os.environ.get('LEAVE_OUT', '').split(); f = W / 'scripts/site/pictures/pictures.json'; D = json.loads(f.read_text()); assert all(any(x['id'] == o for x in D['pictures']) for o in out)
for x in D['pictures']:
    if x['id'] in out:
        (W / f"site/assets/pictures/{x['id']}-top.webp").unlink(); x['file'].startswith('/assets/pictures/') and (W / ('site' + x['file'])).unlink()
if out: D['pictures'] = [x for x in D['pictures'] if x['id'] not in out]; f.write_text(json.dumps(D, ensure_ascii=False, indent=1) + '\n')
def put(p, pairs):
    f = W / p; s = f.read_text()
    for a, b in pairs:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    f.write_text(s)
new = [x['count'] for x in D['pictures'] if x['count'] != 'starter']
put('site/assets/count/steps.js', [("['starter', 'chat-claude', 'chat-chatgpt']", str(['starter', 'chat-claude', 'chat-chatgpt', *new]))])
put('site/privacy.html', [('data-values="starter chat-claude chat-chatgpt"', f'data-values="{" ".join(["starter", "chat-claude", "chat-chatgpt", *new])}"'),
    ('with a button on <a href="what-can-your-agent-do.html">', 'with a button on <a href="pictures.html">Pick a picture</a>, <a href="what-can-your-agent-do.html">')])
put('package.json', [('node scripts/site/build-app-pages.mjs --check && ', 'node scripts/site/build-app-pages.mjs --check && node scripts/site/build-pictures.mjs --check && ')])
# the maker's page says it, read on 31 December 2026: "Outside a project, turning the toggle off also turns the connector off in your new chats until you turn it back on."
put('scripts/site/apps/claude.json', [('That is the real switch for each account, in this one chat. Turn off web search', 'That is the real switch for each account. Outside a project it then stays off in your new chats too, until you turn it on again. Turn off web search')])
put('scripts/site/build-app-pages.mjs', [('one thing at a time. About ten minutes.', 'one thing at a time. This takes a while.'), ('''<li><a href="/${esc(a.other[0])}">Just a chat, for ${esc(a.other[1])}</a></li></ul>''', '''<li><a href="/${esc(a.other[0])}">Just a chat, for ${esc(a.other[1])}</a></li><li><a href="/pictures.html">All our pictures</a>, in one place</li></ul>''')])
# the list is long: cl-1.rm.evidence, 31 December 2026
w = W / 'site/what-can-your-agent-do.html'; t = w.read_text(); assert t.count('About ten minutes, free, with no account.') == 2 and t.count('It takes about ten minutes, and you can stop when you like.') == 1
w.write_text(t.replace('About ten minutes, free, with no account.', 'It takes a while. Free, with no account.').replace('It takes about ten minutes, and', 'It takes a while, and'))
put('site/what-can-your-agent-do.html', [('<p class="wa-all"><a href="agent-behaviour-policy.html">See all the behaviour policies</a></p>', '<p class="wa-all"><a href="agent-behaviour-policy.html">See all the behaviour policies</a> &middot; <a href="pictures.html">All our pictures, in one place</a></p>')])
f = W / 'site/pages.json'; s = f.read_text(); d = json.loads(s); i = next(i for i, x in enumerate(d['pages']) if x['name'] == 'claude')
at = s.rindex('    {', 0, s.index('"name": "claude"'))
f.write_text(s[:at] + '    {\n      "name": "pictures",\n      "label": "Pick a picture (beta)",\n      "file": "pictures.html",\n      "group": "More",\n      "unlisted": true\n    },\n' + s[at:]); json.loads(f.read_text())
