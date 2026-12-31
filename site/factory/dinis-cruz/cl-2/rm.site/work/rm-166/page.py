# Made from drafts/rm.site/rm-140/page.py of cl-1.rm.site. page.py <out.html>: old and new side by side, from changes.py. No script in it.
import difflib, html, re, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from changes import CH, LEFT, A, P, N
def plain(t):
    t = re.sub(r'^<meta [^>]*content="(.*)">$', r'Link preview: \1', t)
    if t.startswith('    "'): t = ' '.join(re.findall(r'"(?:title|text|link)": "(.*?)"', t)) or '(no note)'
    t = re.sub(r'\$\{\(\(\[m.*?\? ', '', t).replace("' : m !== '0' ? '", ' / ').replace("' : 'Nothing", ' / Nothing').replace("')(String(measured).split(' '))}", '').replace("\\'", "'").strip("'")
    t = re.sub(r'</(h\d|p|li|summary)>', ' ', t); t = re.sub(r'\$\{ours.*?\}', '20', t); t = re.sub(r'\$\{published.length\}', '21', t)
    t = re.sub(r'<[^>]*>|^[^<>]*">', '', t); return ' '.join(html.unescape(t).split()).strip("'")
def marked(a, b):
    x, y = a.split(' '), b.split(' '); m = difflib.SequenceMatcher(None, x, y, autojunk=False); o, n = [], []
    if m.ratio() < .35 or not b: return html.escape(a), html.escape(b)
    for op, i, j, k, l in m.get_opcodes():
        s, t = html.escape(' '.join(x[i:j])), html.escape(' '.join(y[k:l]))
        o.append(s if op == 'equal' else f'<del>{s}</del>' if s else ''); n.append(t if op == 'equal' else f'<ins>{t}</ins>' if t else '')
    return ' '.join(filter(None, o)), ' '.join(filter(None, n))
n, out = 0, {}
for nr, g, page, f, a, b, why in CH:
    n += 1; o, w = marked(plain(a), plain(b)); url = 'https://riskmandate.ai/' + page
    out.setdefault(g, []).append(f'<li id="n{n}"><h2 class="n"><b>{n}</b> <a href="{url}">{html.escape(page)}</a></h2><div class="two"><div class="old"><span>Now</span><p>{o}</p></div><div class="new"><span>New</span><p>{w or "<i>Taken out</i>"}</p></div></div>{f"<p class=why>{html.escape(why)}</p>" if why else ""}</li>')
def group(g, open_): return f'<details{" open" if open_ else ""}><summary>{g} <i>{len(out[g])}</i></summary><ol>{"".join(out[g])}</ol></details>'
left = ''.join(f'<li><b>{html.escape(p)}</b>: {html.escape(t)}</li>' for _, p, t in LEFT)
open(sys.argv[1], 'w').write(f'''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>riskmandate.ai: {n} changes, old and new</title>
<style>:root{{--bg:#faf6ea;--card:#fff;--ink:#1a1917;--mute:#57534b;--line:#d9d2bf;--a:#146a4a;--del:#fbe3dd;--ins:#d9efe2}}@media (prefers-color-scheme:dark){{:root{{--bg:#141513;--card:#1d1f1c;--ink:#ecebe4;--mute:#b0ada3;--line:#3d403a;--a:#7fd0ab;--del:#4a261f;--ins:#1f4634}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-wrap:anywhere}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}h1{{font-size:clamp(1.7rem,6vw,2.5rem);line-height:1.15;margin:0 0 8px}}h2{{font-size:1.4rem;margin:36px 0 8px}}h2.n{{font-size:1rem;margin:0 0 8px;font-weight:600}}h2.n b{{display:inline-block;min-width:1.9em;text-align:center;background:var(--a);color:var(--bg);border-radius:8px;padding:0 6px;margin-right:6px}}a{{color:var(--a)}}
ol{{list-style:none;padding:0;margin:0}}ol>li{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px;margin:12px 0}}.two{{display:grid;gap:12px}}@media(min-width:760px){{.two{{grid-template-columns:1fr 1fr}}}}.two span{{font-size:.85rem;font-weight:700;color:var(--mute)}}.two p{{margin:2px 0}}del{{background:var(--del);text-decoration:line-through}}ins{{background:var(--ins);text-decoration:none}}.why,.k{{color:var(--mute);font-size:.95rem;margin:8px 0 0}}
summary{{font-size:1.3rem;font-weight:700;cursor:pointer;padding:12px 0;border-top:1px solid var(--line);margin-top:20px}}summary i{{font-style:normal;color:var(--mute);font-weight:400}}.ask{{background:var(--card);border-left:4px solid var(--a);padding:12px 16px;border-radius:0 12px 12px 0}}ul li{{margin:8px 0}}</style></head>
<body><main><h1>riskmandate.ai: {n} changes, old and new</h1><p>Sentences that were old, wrong, or said more than we can show. Found by cl-2.rm.conductor, looked at again one by one. <b>Not live.</b></p>
<p class="ask"><b>To answer:</b> yes to all, or the green numbers that you do not want.</p>
{group(A, True)}{group(P, True)}{group(N, True)}
<h2>Not changed</h2><ul>{left}</ul>
<p class="k">Release 1.41.36, after the three that wait. Prepared by cl-2.rm.site@dinis, 31 December 2026, from the findings of cl-2.rm.conductor@dinis (rm-141).</p></main></body></html>''')
print(n)
