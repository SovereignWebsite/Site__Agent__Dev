# rm-165, the page for coding agents. python3 changes.py <the site>. Code Apache 2.0, words CC BY 4.0
import json, os, subprocess, sys
P = os.path.dirname(os.path.abspath(__file__)); os.chdir(sys.argv[1])
css = open('scripts/site/apps/page.css').read() + '.cd{background:var(--ink);color:#F7F6F2;padding:14px 16px;border-radius:12px;font:15px/1.5 var(--mono);white-space:pre-wrap;overflow-wrap:anywhere;margin:8px 0 12px}\n.nb{display:inline-block}\nkbd{font:600 .85em var(--mono);border:1px solid var(--border);border-bottom-width:2px;border-radius:5px;padding:1px 6px}\n'
tmp = '../coding.css'; open(tmp, 'w').write(css)
subprocess.run(['node', 'scripts/site/new-page.mjs', 'coding', '--title', 'Just talking with a coding agent? RiskMandate', '--desc', 'The one line to type in Claude Code or Codex when you only want to talk, with the words of the makers, and what stays open.', '--css', tmp, '--body', P + '/body.txt'], check=True); os.remove(tmp)
f = 'site/pages.json'; s = open(f).read(); d = json.loads(s)
i = next(n for n, p in enumerate(d['pages']) if p.get('name') == 'claude'); assert json.dumps(d, indent=2, ensure_ascii=False) + '\n' == s
d['pages'].insert(i + 1, {**d['pages'][i], 'name': 'coding', 'label': 'Just talking with a coding agent (beta)', 'file': 'coding.html'})
open(f, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
f = 'scripts/site/build-app-pages.mjs'; s = open(f).read(); a = '<li><a href="/pictures.html">All our pictures</a>, in one place</li>'; assert s.count(a) == 1
open(f, 'w').write(s.replace(a, '<li><a href="/coding.html">Claude Code or Codex?</a> One line to type, and no picture</li>' + a))
subprocess.run(['node', 'scripts/site/add-licence-chrome.mjs'], check=True, stdout=subprocess.DEVNULL)
