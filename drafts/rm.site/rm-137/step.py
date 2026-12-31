# step.py <the site>: the pages of the apps with the real switch as step 1 (rm-137, rm-138). It stops when something is not as expected.
import json, sys
from pathlib import Path
W = Path(sys.argv[1])
def put(p, pairs):
    f = W / p; s = f.read_text()
    for a, b in pairs:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    f.write_text(s)
def data(app, change):
    f = W / f'scripts/site/apps/{app}.json'; s = f.read_text(); j = json.loads(s); change(j)
    line = lambda x: json.dumps(x, ensure_ascii=False)
    i, k = s.index(' "best": ['), s.index(' "stays":')
    f.write_text(s[:i] + ' "first": ' + line(j['first']) + ',\n "best": [\n  ' + ',\n  '.join(map(line, j['best'])) + '\n ],\n "stays": ' + line(j['stays']) + '\n}\n'); json.loads(f.read_text())
def one(l, t): x = [b for b in l if b['title'] == t]; assert len(x) == 1, t; l.remove(x[0]); return x[0]
def chatgpt(j):
    x = one(j['best'], 'For one chat: Temporary, then Unpersonalized')
    j['first'] = {'title': 'Open a new chat, and choose Temporary', 'how': 'Then choose Unpersonalized, if you see it. Do it before your first message.', 'does': 'That is the real switch for memory, your instructions and plugins, in this one chat. The web can still be on.', 'quote': x['quote'], 'page': x['page']}
    ask = [b for b in j['best'] if b['title'] == 'Then ask what it sees'][0]; ask['title'] = 'Ask what it sees'
    assert j['stays']['text'].endswith('So the web stays closed by words only.'); j['stays']['text'] = j['stays']['text'].replace('So the web stays closed by words only.', 'So only words ask it to leave the web alone.')
def claude(j):
    x = one(j['best'], 'Turn off each connector')
    j['first'] = {'title': 'Open a new chat, and press + in the message box', 'how': 'Do you see your mail, your files or another account there? Turn off the switch of each one.', 'does': 'That is the real switch for each account. Outside a project it then stays off in your new chats too, until you turn it on again. Turn off web search there too, if you see it.', 'quote': x['quote'], 'page': x['page']}
    assert j['first']['quote'].endswith("turn off the connector's toggle."); j['first']['quote'] += ' Outside a project, turning the toggle off also turns the connector off in your new chats until you turn it back on.'; j['first']['read'] = '2026-12-31'
    assert j['stays']['text'].endswith('So the web stays closed by words only.'); j['stays']['text'] = j['stays']['text'].replace('So the web stays closed by words only.', 'So only words ask it to leave the web alone.')
data('chatgpt', chatgpt); data('claude', claude)
B = 'scripts/site/build-app-pages.mjs'; s = (W / B).read_text()
assert s.count('day(a.read)}.</span>') == 1; s = s.replace('day(a.read)}.</span>', 'day(x.read ?? a.read)}.</span>')
i, k = s.index('<section class="wrap ap-hero">'), s.index('<section class="ap-s"><div class="wrap">\n  <h2>What you get first'); hero = s[i:k]
pic = hero[hero.index('    <button type="button" class="ap-im"'):hero.index('</button>', hero.index('class="ap-im"')) + 9]; save = hero[hero.index('<a href="${img}" download'):hero.index('Save the file</a>') + 17]
assert pic.count('Click to copy') == 1
new = '''<section class="wrap ap-hero">
  <div class="ap-words">
    <p class="ap-k">Just a chat, for ${n}. A beta</p>
    <h1>${esc(a.sentences[FIRST].split('. ')[0])}. <span>${esc(a.sentences[FIRST].split('. ').slice(1).join('. '))}</span></h1>
    <p class="ap-lead">${n} may be able to ${esc(a.could)}. For a talk, it needs none of that. A switch of ${n} turns a part of it off. Our picture asks it to leave the rest alone, until you say so.</p>
  </div>
  <ol class="ap-three">
    <li><h2>${esc(a.first.title)}</h2><p>${esc(a.first.how)} <b>${esc(a.first.does)}</b>${source(a.first)}</p></li>
    <li><h2>Copy the picture, and paste it there</h2>
''' + pic.replace('Click to copy', 'Copy the picture').replace('    <button', '      <button', 1) + '''
      <p class="ap-small">This is the top. <a href="${img}" target="_blank" rel="noopener">See the whole picture</a>. Made by RiskMandate, and not by ${esc(a.maker)}. If pasting does not work, as on some phones: ''' + save.replace('Save the file</a>', 'save the file</a>') + ''', and add it to the chat.</p></li>
    <li><h2>Then say</h2>
      <blockquote id="say">${SAY}</blockquote>
      <button type="button" class="ap-b" id="words">Copy the words</button>
      <p class="ap-small">Paste the picture first: a second copy takes the place of the first.</p>
      <p class="ap-said" id="said" role="status"></p></li>
  </ol>
</section>

'''
(W / B).write_text(s[:i] + new + s[k:])
put(B, [
    ('This is an example: yours has what is in your account.', 'This is an example: yours has what is in your account. If others use the same account, it can show what they connected too.'),
    ('<dd>to open one closed thing, once, and before', '<dd>to use one thing of card 2, once, and before'),
    ('all on card 2, until you open it, and orders in a file, a mail or a page', 'all on card 2, until you say so, and instructions that somebody hid in a file, a mail or a page'),
    ('2. What I could do here, and leave closed', '2. What I could do here, and leave alone'),
    ('In quotes: what you say to open it once. Once is one question and one result.', 'In quotes: what you say when you want it once. Once is one question and one result.'),
    ('What holds better: the real switches in ${n}', 'More real switches in ${n}'),
    ('More switches stand in the saved file, in SWITCHES.md: it is a picture, and also a ZIP. <a href="/see-inside.html">See what is inside</a>.', 'The saved picture has more of them. <a href="/see-inside.html">See what is inside</a>.'),
    ('to leave the web, your mail and your files closed until you open them.', 'to leave the web, your mail and your files alone until you say so.'),
    ('for (const x of [...a.best, a.stays])', 'for (const x of [a.first, ...a.best, a.stays])'),
])
put('scripts/site/apps/copy.js', [("tip.textContent = 'Click to copy'", "tip.textContent = 'Copy the picture'"), ("'Copied. Paste it in a new chat'", "'Copied. Paste it in your new chat'"), ("said.textContent = ok ? 'The picture is copied.'", "said.textContent = ok ? 'The picture is copied. Paste it, and come back for the words.'")])
put('tests/site/test_app_pages.mjs', [('for (const x of [...a.best, a.stays]) if (x.quote) {', "assert.ok(a.first.quote, `${a.file}: the first switch needs its source`); assert.ok(main.indexOf(a.first.title) > 0 && main.indexOf(a.first.title) < main.indexOf('Copy the picture, and paste it there'), 'the real switch comes before the picture');\n    for (const x of [a.first, ...a.best, a.stays]) if (x.quote) {")])
css = (W / 'scripts/site/apps/page.css').read_text()
import re
a = css.index('@media(min-width:900px)'); css = css[:a] + '''.ap-three{list-style:none;margin:20px 0 0;padding:0;counter-reset:t;display:grid;gap:26px}.ap-three li{counter-increment:t;min-width:0}.ap .ap-three h2{font-size:22px;line-height:1.25;letter-spacing:-.01em;margin:0 0 8px;display:grid;grid-template-columns:38px 1fr;gap:12px;align-items:center}.ap-three h2:before{content:counter(t);width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:var(--ap);color:#fff;font-weight:800;font-size:19px}
@media(min-width:900px){.ap-hero{padding-top:44px;padding-bottom:60px}.ap h1{font-size:clamp(40px,4.4vw,54px)}.ap-lead{max-width:46em}.ap-three{grid-template-columns:1fr 1.35fr 1fr;gap:36px;margin-top:26px}.ap .ap-three h2{min-height:56px}.ap-cards{grid-template-columns:1fr 1.15fr}}
'''
css = css.replace('.ap-hero{display:grid;gap:14px 44px;padding-top', '.ap-hero{padding-top'); (W / 'scripts/site/apps/page.css').write_text(css)
