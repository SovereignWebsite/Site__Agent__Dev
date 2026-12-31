# rm-165, the pages for Gemini and Copilot. python3 changes.py <the site> <folder of cl-2.rm.picture>. Code Apache 2.0, words CC BY 4.0
import hashlib, json, os, sys, zipfile
from PIL import Image
S = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(sys.argv[2]); os.chdir(sys.argv[1]); J = 'site/assets/just-a-chat/'
def put(f, pairs):
    s = open(f).read()
    for a, b in pairs: assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b)
    open(f, 'w').write(s)
UNTRIED = {'gemini': 'Nobody has tried this picture in Gemini yet. We also do not know if a temporary chat takes a picture. If it does not, take the rules as words: they are in step 2.',
           'copilot': 'Nobody has tried this picture in Copilot yet. We also do not know if a temporary chat takes a picture. If it does not, take the rules as words: they are in step 2.'}
for a in UNTRIED:
    d = json.load(open(f'{D}/{a}.json')); png = open(f'{D}/just-chat__{a}__v1.png', 'rb').read(); assert hashlib.sha256(png).hexdigest() == d['picture']['sha256']
    open(J + d['picture']['file'], 'wb').write(png); im = Image.open(f'{D}/just-chat__{a}__v1.png').convert('RGB'); assert im.size == (d['picture']['width'], d['picture']['height'])
    im.crop((0, 0, 980, 652)).resize((960, 639), Image.LANCZOS).save(f'{J}{a}-top.webp', 'WEBP', quality=86, method=6)
    open(f'{J}{a}-share.jpg', 'wb').write(open(f'{S}/{a}-share.jpg', 'rb').read())
    d['first'] = d['best'].pop(0); d['other'] = ['claude.html', 'Claude']; d['untried'] = UNTRIED[a]
    if a == 'gemini': d['keeps'] = {'text': 'Google keeps a temporary chat for around two months, and human reviewers may read chats.', 'quote': 'Regardless of your settings, Google uses your chats to respond to you and help protect Google, our users, and the public, including with help from human reviewers.', 'page': 'https://support.google.com/gemini/answer/13594961'}
    if a == 'copilot': d['keeps'] = {'text': 'We do not know if people at Microsoft may read your chats. We did not find a plain answer.', 'quote': None}
    d['rules'] = zipfile.ZipFile(f'{D}/just-chat__{a}__v1.png').read('RULES.txt').decode().strip()  # the same words as in the saved picture
    if a == 'copilot':  # its first switch is a setting, so the new chat has to be named
        d['first']['how'] += ' Then open a new chat.'; assert d['first']['does'].startswith('Then Copilot does not'); d['first']['does'] = d['first']['does'].replace('Then Copilot does not', 'Copilot then does not', 1)
    if a == 'copilot':  # the words of the picture itself
        r = next(r for r in d['card2'] if r[0] == 'Tasks'); assert r[1] == 'send mail, manage files (Premium or Pro)'; r[1] = 'send mail, work on your files (Premium or Pro)'
    open(f'scripts/site/apps/{a}.json', 'w').write(json.dumps(d, ensure_ascii=False, indent=1) + '\n')
put('scripts/site/build-app-pages.mjs', [
    ('${esc(a.stays.text)}${source(a.stays)}</p>', '${esc(a.stays.text)}${source(a.stays)}</p>${a.keeps ? `\n  <p class="ap-note"><b>Who may read it:</b> ${esc(a.keeps.text)}${source(a.keeps)}</p>` : \'\'}'),
    ('until you say so.</p>\n  </div>', 'until you say so.</p>${a.untried ? `\n    <p class="ap-note" style="margin-top:16px"><b>Not tried yet.</b> ${esc(a.untried)}</p>` : \'\'}\n  </div>'),
    ('<li>It is new. We have seen first answers in ${n}, with versions before this one, and no long talks yet.</li>', '<li>${a.untried ? `It is new, and nobody has tried it in ${n} yet. Card 2 is made from the pages of ${esc(a.maker)}, and not from what we saw.` : `It is new. We have seen first answers in ${n}, with versions before this one, and no long talks yet.`}</li>'),
    ('<li><a href="/coding.html">', '${more(a)}<li><a href="/coding.html">'),
    ('and add it to the chat.</p></li>', 'and add it to the chat.</p>${a.rules ? `\n      <details class="ap-small"><summary>No picture possible? Take the rules as words</summary><p><button type="button" class="ap-b" id="rules-copy">Copy the rules</button></p><p>Paste them in place of the picture. Then say the words of step 3.</p><blockquote id="rules" style="white-space:pre-wrap;overflow-wrap:anywhere">${esc(a.rules)}</blockquote></details>` : \'\'}</li>'),
    ('function body(a) {', "// the apps whose picture nobody has tried yet, for the list at the end of each page\nconst more = (a) => apps.filter((x) => x.untried && x.file !== a.file).map((x) => `<li><a href=\"/${x.file}\">Just a chat, for ${esc(x.app)}</a>, not tried yet</li>`).join('');\nfunction body(a) {")])
put('scripts/site/apps/copy.js', [('  document.getElementById(\'words\')', '''  var rules = document.getElementById('rules-copy');
  if (rules) rules.addEventListener('click', function () {
    Promise.resolve().then(function () { return navigator.clipboard.writeText(document.getElementById('rules').textContent); })
      .then(function () { rules.textContent = 'Copied. Paste them in your new chat'; said.textContent = 'The rules are copied.'; }, function () { said.textContent = 'Your browser did not let us copy. Select the rules, and copy them.'; });
  });
  document.getElementById('words')''')])
put('site/assets/count/steps.js', [("'chat-chatgpt', ", "'chat-chatgpt', 'chat-gemini', 'chat-copilot', ")])
put('site/privacy.html', [('data-values="starter chat-claude chat-chatgpt ', 'data-values="starter chat-claude chat-chatgpt chat-gemini chat-copilot '),
    ('or <a href="chatgpt.html">for ChatGPT</a>', '<a href="chatgpt.html">for ChatGPT</a>, <a href="gemini.html">for Gemini</a>, or <a href="copilot.html">for Copilot</a>')])
f = 'site/pages.json'; d = json.load(open(f)); i = next(n for n, p in enumerate(d['pages']) if p.get('name') == 'coding')
for k, (a, n) in enumerate([('gemini', 'Gemini'), ('copilot', 'Copilot')]): d['pages'].insert(i + k, {**d['pages'][i + k], 'name': a, 'label': f'Just a chat, for {n} (beta)', 'file': f'{a}.html'})
open(f, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
