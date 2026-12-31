# changes.py <the site> <a clone of SovereignWebsite/Site__Tool__Images>: the viewer v0.2.1, byte for byte from commit fd29e51.
# It stops when a file has another hash than the one in files.json there, or the maker of the page is not as expected. Code Apache 2.0
import hashlib, json, subprocess, sys
W, T = sys.argv[1:]; AT = 'fd29e51'
get = lambda f: subprocess.check_output(['git', '-C', T, 'show', f'{AT}:site/v0.2.1/{f}'])
said, sha = json.loads(get('files.json'))['sha256'], lambda b: hashlib.sha256(b).hexdigest()
M = W + '/scripts/site/build-see-inside.mjs'; s = open(M).read()
def put(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
put("'Site__Tool__Images e58d4ec, site/v0.2.0'", f"'Site__Tool__Images {AT}, site/v0.2.1'")
for f in ('markdown.mjs', 'see-inside.mjs', 'viewer.css', 'viewer.mjs', 'words.mjs'):
    p, new = f'{W}/site/assets/see-inside/viewer/{f}', get(f); old = sha(open(p, 'rb').read()); assert sha(new) == said[f], f
    assert s.count(f"'{f}': '{old}'") == 1, f
    if old == said[f]: print('the same', f); continue
    put(f"'{f}': '{old}'", f"'{f}': '{said[f]}'"); open(p, 'wb').write(new); print('new     ', f)
open(M, 'w').write(s)
