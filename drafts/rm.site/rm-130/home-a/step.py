# step.py <the site>: drawing A on top of the home page (Dinis Cruz, 31 December 2026, event 97a61336: "I prefer version A"). What stood there for teams stands below it, whole.
import shutil, sys
from pathlib import Path
W, P = Path(sys.argv[1]), Path(__file__).parent
def put(p, pairs):
    f = W / p; s = f.read_text()
    for a, b in pairs:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    f.write_text(s)
for a in ('claude', 'chatgpt'): shutil.copy(P / f'{a}-scene.webp', W / f'site/assets/just-a-chat/{a}-scene.webp')
card = lambda c, app: f'''      <a class="pk {c}" href="/{app.lower()}.html"><span class="pk-im"><img src="/assets/just-a-chat/{app.lower()}-scene.webp" width="872" height="320" alt=""></span><span class="pk-in"><b class="pk-h">{app}</b><span class="pk-s">One switch, one picture, one sentence.</span><span class="pk-go">Just a chat, for {app}</span></span></a>\n'''
put('site/index.html', [
    ('<main class="phero">\n  <div class="wrap">\n    <span class="eyebrow"><span class="d"></span> From one agent to hundreds</span>\n    <h1>We can control <span class="it">your agents.</span></h1>',
     '<main>\n<section class="pk-top" aria-labelledby="chat">\n  <div class="wrap">\n    <h1 id="chat">Just want to chat? Tell your AI so.</h1>\n    <p class="pk-lead">It may read your mail, open your files and search the web. One picture asks it to leave all of that alone, until you say so.</p>\n    <div class="pks">\n'
     + card('pk-c', 'Claude') + card('pk-g', 'ChatGPT')
     + '      <a class="pk pk-a" href="/what-can-your-agent-do.html"><span class="pk-in"><b class="pk-h">Another one</b><span class="pk-s">A picture for every agent. It asks you what you want, one thing at a time.</span><span class="pk-go">What can it do?</span></span></a>\n'
     + '    </div>\n    <p class="pk-n"><b>Words, and not a lock.</b> The pages for Claude and ChatGPT begin with the real switch.</p>\n  </div>\n</section>\n<section class="phero" id="teams">\n  <div class="wrap">\n    <span class="eyebrow"><span class="d"></span> You run agents at work?</span>\n    <h2>We can control <span class="it">your agents.</span></h2>'),
    ('    </div>\n  </div>\n</main>', '    </div>\n  </div>\n</section>\n</main>'),
    ('.phero .meta a,.phero .sub a{', '''.phero h2{font-size:clamp(34px,5.2vw,60px);letter-spacing:-.04em;line-height:1.02;margin:26px 0 0;color:var(--fg);max-width:900px}
/* the top: pick your AI */
.pk-top{background:#FBF7EA;color:var(--text);padding:46px 0 44px}.pk-top h1{font-size:clamp(34px,5vw,60px);line-height:1.05;letter-spacing:-.035em;font-weight:800;margin:0}.pk-lead{font-size:clamp(18px,1.7vw,21px);line-height:1.5;color:var(--muted);margin-top:14px;max-width:38em}
.pks{display:grid;gap:18px;margin-top:26px}.pk{display:flex;flex-direction:column;background:#fff;border:2px solid var(--k);border-radius:20px;overflow:hidden;color:var(--text);text-decoration:none}.pk-c{--k:#A3482C;--kp:#F3DFCF}.pk-g{--k:#0B6B4F;--kp:#DCEBDC}.pk-a{--k:#3B3A36}.pk-im{background:var(--kp);display:block}.pk-im img{display:block;width:100%;height:auto}.pk-in{padding:16px 18px 18px;display:grid;gap:8px;flex:1;align-content:end}.pk-h{font-size:28px;line-height:1.15;letter-spacing:-.02em;color:var(--k)}.pk-s,.pk-n{font-size:16px;line-height:1.5;color:var(--muted)}.pk-n{margin-top:16px}.pk-n b{color:var(--text)}
.pk-go{display:grid;place-items:center;text-align:center;min-height:56px;padding:10px 18px;margin-top:6px;border-radius:14px;background:var(--k);color:#fff;font-size:19px;font-weight:800}.pk:hover .pk-go{filter:brightness(1.1)}.pk:focus-visible{outline:4px solid var(--k);outline-offset:3px}
@media(min-width:900px){.pks{grid-template-columns:1fr 1fr .8fr}}
@media(max-width:899px){.pk-top{padding:26px 0 30px}.pks{gap:14px;margin-top:20px}.pk{flex-direction:row;align-items:stretch}.pk-im{flex:0 0 36%;display:grid;place-items:center}.pk-in{align-content:center;padding:14px}.pk-go{display:none}.pk-h{font-size:23px}.pk-h:after{content:" \\2192"}}
.phero .meta a,.phero .sub a{'''),
])
put('tests/site/test_starter.mjs', [
    ("test('the starter page is on the site, and not in the menu or on the home page yet', () => {\n  // The lead's decision of 30 December 2026. When it changes, change this test with it.", "test('the starter page is on the site and on the home page, and not in the menu', () => {\n  // The lead's decision of 30 December 2026, and of 31 December 2026 for the home page: drawing A, with the third card."),
    ("assert.ok(!readFileSync(join(ROOT, 'site/index.html'), 'utf8').includes(PAGE), 'the home page names the starter page');", "const home = readFileSync(join(ROOT, 'site/index.html'), 'utf8'); for (const f of ['claude.html', 'chatgpt.html', PAGE]) assert.ok(home.slice(0, home.indexOf('id=\"teams\"')).includes(`href=\"/${f}\"`), `the top of the home page does not lead to ${f}`);"),
])
