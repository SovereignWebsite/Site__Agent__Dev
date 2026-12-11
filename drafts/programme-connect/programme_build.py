# Builds programme/index.html from programme.json with the shared template.
#   python3 programme_build.py <programme.json> <out index.html>
# In the cell's repository this becomes programme/build.py, with tmpl/ at the area root.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tmpl.page import page
from tmpl import parts as P

src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
projects = d['projects']


def slug(text):
    return re.sub(r'[^a-z0-9]+', '-', text.lower()).strip('-')[:60]


cards = [P.item_card(f"{slug(p['name'])}-{i}", w, f"From {p['name']} ({p['owner']}).", p['state'], p['name'])
         for p in projects for i, w in enumerate(p['waits_on_dinis'], 1)]
blocked = sum(1 for p in projects if 'blocked' in p['state'])
body = (
    P.h(1, 'All projects, one view') +
    P.p(f"As of {d['as_of']}, by {d['owner']}. cl-8 in detail; other accounts listed, detail to come from their maestros.", 'muted') +
    '<p class="muted">Data: ' + P.link('programme.json', 'programme.json') + '. ' + P.link('connect/', 'Connect this device') + '</p>' +
    P.stats([(len(projects), 'projects on cl-8'), (blocked, 'blocked or partly blocked'),
             (len(cards), 'items waiting on Dinis'), (len(d['accounts']), 'accounts')]) +
    P.needs_you(cards) +
    P.chat_box() +
    P.h(2, 'cl-8 projects') +
    P.table(['Project and owner', 'State', 'Where it is', 'Waiting on Dinis', 'Depends on'],
            [[P.raw(f"<b>{P.E(p['name'])}</b><br><span class=\"muted\">{P.E(p['owner'])}</span>"), P.raw(P.state(p['state'])),
              p['summary'], P.raw(P.items(p['waits_on_dinis'], 'nothing')), '; '.join(p['depends_on']) or 'none'] for p in projects]) +
    P.h(2, 'Accounts') +
    P.table(['Account', 'Maestro', 'Focus', 'Last seen', 'Project detail'],
            [[P.raw(f"<b>{P.E(a['id'])}</b>"), a['maestro'], a['focus'], a.get('last_seen', '') or '', a['detail']] for a in d['accounts']]) +
    P.h(2, 'Sources') + P.items(d['sources'])
)
html = page(title='Programme board: all projects',
            description='One view of every project across the accounts: owner, state, what waits on Dinis, dependencies.',
            path='programme/', mark='Programme board v0.2 (template draft)', body=body, footer=d['basis'],
            scripts=['programme/lane.js'], lane=True)
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
open(out, 'w').write(html)
print('built', out, len(html))
