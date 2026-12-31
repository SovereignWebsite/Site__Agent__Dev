#!/usr/bin/env python3
"""python3 test.py: both programs, with a made-up server on this machine and made-up words. No real key, no request to anywhere else."""
import base64, hashlib, http.server, json, os, re, shutil, subprocess, sys, tempfile, threading, time, unittest, zipfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sha = lambda t: hashlib.sha256(t.encode()).hexdigest()


class Made(http.server.BaseHTTPRequestHandler):
    """It does what the published package sgraph-ai-app-send 0.34.0 does for these addresses. S is its whole memory."""
    S = None
    def log_message(self, *a): pass
    def say(self, code, body, plain=True):
        raw = (json.dumps(body) if plain else body).encode(); self.send_response(code)
        if code == 302: self.send_header('Location', f'http://127.0.0.1:{self.server.server_port}/elsewhere')
        self.send_header('Content-Length', str(len(raw))); self.end_headers(); self.wfile.write(raw)
    def do(self):
        S, raw = self.S, self.rfile.read(int(self.headers.get('Content-Length', 0))); S['log'].append((self.command, self.path, dict(self.headers), raw))
        if S.get('trick'):
            t = S['trick'](self.path)
            if t: return self.say(*t)
        no = lambda c=403: self.say(c, {'detail': 'Forbidden ' + S['leak']()})
        m = re.fullmatch(r'/api/vault/(?:append/)?(\w+)/([a-z0-9]{8,24})(/lane)?', self.path)
        if not m: return no(404)
        what, v = m[1], S['vaults'].get(m[2]); wk, lk = self.headers.get('x-sgraph-vault-write-key', ''), self.headers.get('x-sgraph-vault-enum-key', '')
        if m[3] and self.command == 'PUT':
            if v and v['w'] != sha(wk): return no()
            S['vaults'].setdefault(m[2], {'w': sha(wk), 'a': [], 'e': '', 'm': {}}); return self.say(200, {'status': 'completed'})
        if not v or v.get('gone'): return no()
        b = json.loads(raw)
        if what in ('configure', 'purge', 'destroy') and v['w'] != sha(wk): return no()
        if what in ('list', 'fetch') and v['e'] != sha(lk): return no()
        if what == 'configure': v['a'], v['e'] = b['append_anchors'], b['enum_key_hash']; return self.say(200, {'status': 'configured'})
        if what == 'write':
            if sha(b['append_token']) not in v['a'] and not S.get('sleepy'): return no()
            S['n'] += 1; v['m'][(b['append_token'], f'{S["n"]:013d}_{os.urandom(12).hex()}.enc')] = base64.b64decode(b['payload']); return self.say(200, {'ok': True})
        if what == 'list':
            if S.get('late'): S['late'](v)
            all_ = sorted((k for k in v['m'] if k[1] > b.get('after_file_id', '')), key=lambda k: k[1]); some = all_[:b['limit']]
            return self.say(200, {'status': 'ok', 'entries': [{'inbox': i, 'file_id': f, 'received': 1} for i, f in some], 'truncated': len(all_) > len(some)})
        if what == 'fetch': return self.say(200, {'status': 'ok', 'files': [{'file_id': f, 'content': base64.b64encode(v['m'][(b['inbox'], f)]).decode()} for f in b['file_ids'] if (b['inbox'], f) in v['m']], 'missing': []})
        if what == 'purge':
            assert len(b['file_ids']) <= 100
            if not S.get('lazy'): [v['m'].pop((b['inbox'], f), None) for f in b['file_ids']]
            return self.say(200, {'status': 'ok', 'purged': b['file_ids'], 'missing': []})
        if what == 'destroy' and b['vault_id'] == m[2]: v.clear(); v['gone'] = True; return self.say(200, {'status': 'deleted'})
        return no(400)
    do_GET = do_POST = do_PUT = do_DELETE = do


class LaneTest(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp()); self.f = self.t / 'lane'; self.S = {'vaults': {}, 'log': [], 'n': 0, 'leak': self.secrets}; self.said = ''
        self.H = type('H', (Made,), {'S': self.S}); self.s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), self.H); threading.Thread(target=self.s.serve_forever, daemon=True).start()
    def tearDown(self):
        self.assertNotIn('Traceback', self.said)
        self.s.shutdown(); self.s.server_close(); shutil.rmtree(self.t)
    def secrets(self): return ' '.join((self.f / n).read_text() for n in ('write-key', 'list-key', 'token', 'token.new') if (self.f / n).exists())
    def run_(self, *a, ok=True, env=None):
        before = self.secrets().split()
        r = subprocess.run([sys.executable, HERE / 'lane.py', '--test', str(self.s.server_port), self.f, *map(str, a)], capture_output=True, text=True, env={**os.environ, **(env or {})}); out = r.stdout + r.stderr; self.said += out
        for k in {*before, *self.secrets().split()}: self.assertNotIn(k, out); self.assertNotIn(k[:12], out); self.assertNotIn(sha(k), out)
        self.assertEqual(r.returncode == 0, ok, out); return out.strip()
    def vault(self): return self.S['vaults'][(self.f / 'vault').read_text()]
    def add(self, n=1, text=b'made up'):
        t = (self.f / 'token').read_text()
        for _ in range(n): self.S['n'] += 1; self.vault()['m'][(t, f'{self.S["n"]:013d}_{os.urandom(12).hex()}.enc')] = text

    def test_a_whole_life(self):
        self.assertRegex(self.run_('make'), r'^done: lane [a-z0-9]{24}, 0 messages$'); self.assertEqual(self.run_('count'), '0 wait, 0 not fetched')
        self.add(3); self.assertEqual(self.run_('count'), '3 wait, 3 not fetched. Numbers: 1-3')
        self.assertIn('Nothing was fetched', self.run_('fetch', 2, ok=False)); self.assertEqual(list((self.f / 'messages').iterdir()), [])
        self.assertEqual(self.run_('fetch', 3), 'done: 3 fetched'); self.assertEqual(base64.b64decode((self.f / 'messages/0002.txt').read_text()), b'made up'); self.assertEqual(self.run_('fetch', 3), 'done: 0 fetched')
        self.assertEqual(self.run_('delete', '2'), 'done: 1 deleted, 2 wait'); self.assertFalse((self.f / 'messages/0002.txt').exists())
        old = (self.f / 'token').read_text(); self.assertIn('refused 5 times', self.run_('token')); self.assertNotEqual(old, (self.f / 'token').read_text())
        self.add(1); self.assertEqual(self.run_('count'), '3 wait, 1 not fetched. Numbers: 1, 3-4')          # the messages of the old token still count, and 2 is not used again
        self.assertIn('Nothing was deleted', self.run_('close', 2, ok=False)); self.assertIn('the lane is closed', self.run_('close', 3)); self.assertTrue(self.vault_gone())
        self.assertEqual([p.name for p in self.f.rglob('*')], ['messages'])
    def vault_gone(self): return all(v.get('gone') for v in self.S['vaults'].values())
    def test_files_are_for_one(self):
        self.run_('make'); self.add(); self.run_('fetch', 1)
        for p in [self.f, *self.f.rglob('*')]: self.assertEqual(p.stat().st_mode & 0o077, 0, p)
        os.chmod(self.f / 'token', 0o640); self.assertIn('others can read', self.run_('token', ok=False)); os.chmod(self.f, 0o755); self.assertIn('open to others', self.run_('count', ok=False))
    def test_what_goes_out(self):
        self.run_('make'); first = (self.f / 'token').read_text(); keys = self.secrets().split(); self.run_('token'); self.add(); self.run_('fetch', 1); self.run_('delete', 'all', 1); new = (self.f / 'token').read_text(); self.run_('close', 0)
        for method, path, head, raw in self.S['log']:
            for k in [*keys, new]: self.assertNotIn(k, path)
            if '/append/configure/' in path: self.assertNotIn(first.encode(), raw); self.assertNotIn(new.encode(), raw)          # the server gets the hash of a token when it is set
            self.assertNotIn('Authorization', head); self.assertFalse([h for h in head if 'access' in h.lower()])
    def test_the_old_token_has_to_be_refused(self):
        self.run_('make'); old = (self.f / 'token').read_text(); self.S['sleepy'] = True; self.assertIn('STILL TAKEN', self.run_('token', ok=False)); self.assertEqual(old, (self.f / 'token').read_text())
        self.S['sleepy'] = False; self.assertIn('done', self.run_('token'))
        self.S['trick'] = lambda p: (403, 'blocked on the way', False) if '/append/write/' in p else None; self.assertEqual(self.run_('token', ok=False), 'failed: the server said 403')          # not the server's own no
    def test_an_answer_is_never_printed(self):
        self.run_('make')
        for code in (400, 403, 404, 500): self.S['trick'] = lambda p: (code, {'detail': self.secrets()}); self.assertEqual(self.run_('count', ok=False), f'failed: the server said {code}')
        self.S['trick'] = lambda p: (200, self.secrets(), False); self.assertIn('does not know', self.run_('count', ok=False))
        self.S['trick'] = lambda p: (200, {'status': 'ok', 'entries': [{'inbox': '../x', 'file_id': self.secrets()}]}); self.assertIn('does not know', self.run_('count', ok=False))
    def test_no_redirect(self):
        self.run_('make'); self.S['trick'] = lambda p: (302, {}); self.assertEqual(self.run_('count', ok=False), 'failed: the server said 302'); self.assertFalse([1 for l in self.S['log'] if l[1] == '/elsewhere'])
    def test_make_goes_on_where_it_stopped(self):
        self.S['trick'] = lambda p: (500, {}) if 'configure' in p else None; self.run_('make', ok=False); v = (self.f / 'vault').read_text(); self.assertIn('no lane', self.run_('count', ok=False))
        self.S['trick'] = None; self.assertIn(v, self.run_('make')); self.assertIn('already', self.run_('make', ok=False)); self.assertEqual(len(self.S['vaults']), 1)
    def test_many(self):
        self.run_('make'); self.add(450); self.assertEqual(self.run_('count'), '450 wait, 450 not fetched. Numbers: 1-450'); self.assertIn('and not 449', self.run_('delete', 'all', 449, ok=False)); self.assertEqual(self.run_('delete', 'all', 450), 'done: 450 deleted, 0 wait')
    def test_the_two_caps(self):
        self.run_('make'); self.add(61); self.assertIn('61 wait, and that is more than 60. Nothing was fetched', self.run_('fetch', 500, ok=False)); self.run_('delete', 'all', 61)
        self.add(2); big = self.f / 'messages/9999.txt'; big.touch(0o600); os.truncate(big, 99_999_985); self.assertIn('stopped at number 63, after 1', self.run_('fetch', 2, ok=False)); self.assertEqual(len(list((self.f / 'messages').iterdir())), 2)
    def test_junk_and_one_good_message(self):
        for n in (61, 200):
            self.tearDown(); self.setUp(); self.run_('make'); self.add(n // 2); self.add(1, b'the good one'); self.add(n - n // 2 - 1); good = n // 2 + 1
            for how in (('fetch', n), ('fetch', 'first', 60), ('fetch', 'only', good)): self.assertIn('Nothing was fetched', self.run_(*how, ok=False))
            self.assertIn('a new token first', self.run_('fetch', 'only', '1-3', ok=False)); self.run_('token'); t = (self.f / 'token').read_text()
            self.assertIn('no more than 60', self.run_('fetch', 'first', 61, ok=False)); self.assertIn('no more than 60', self.run_('fetch', 'only', '1-61', ok=False)); self.assertIn('does not wait', self.run_('fetch', 'only', '1,999', ok=False))
            self.assertEqual(self.run_('fetch', 'first', 60), 'done: 60 fetched'); self.assertEqual(sorted(p.name for p in (self.f / 'messages').iterdir()), [f'{i:04d}.txt' for i in range(1, 61)])          # the oldest
            here = {p.name: base64.b64decode(p.read_text()) for p in (self.f / 'messages').iterdir()}
            if good > 60: self.assertEqual(self.run_('delete', '1-60'), f'done: 60 deleted, {n - 60} wait'); self.run_('fetch', 'first', 60); here = {p.name: base64.b64decode(p.read_text()) for p in (self.f / 'messages').iterdir()}
            self.assertEqual([k for k, v in here.items() if v == b'the good one'], [f'{good:04d}.txt'])
            self.add(1, b'after the new token'); self.assertIn('done', self.run_('fetch', 'only', n + 1)); self.assertEqual((t in [k[0] for k in self.vault()['m']]), True)
            left = [i for i in range(61 if good > 60 else 1, n + 1) if i != good]; self.run_('delete', ','.join(map(str, left))); self.assertEqual(self.run_('count'), f'2 wait, 0 not fetched. Numbers: {good}, {n + 1}'); self.assertEqual(self.run_('fetch', 2), 'done: 0 fetched')
    def test_close_says_what_is_left_to_do_by_hand(self):
        self.run_('make'); (self.f / 'opened').mkdir(0o700); (self.f / 'pinned.json').write_text('{}'); self.assertIn('STILL HERE, to delete by hand, and to write the date down: what was opened and the pinned key', self.run_('close', 0)); self.assertTrue((self.f / 'pinned.json').exists())
    def test_a_delete_that_does_nothing_is_seen(self):
        self.run_('make'); self.add(); self.S['lazy'] = True; self.assertIn('still there', self.run_('delete', '1', ok=False)); self.assertIn('still there', self.run_('close', 1, ok=False)); self.assertTrue((self.f / 'write-key').exists())
        self.S['lazy'] = False; self.assertIn('Nothing was deleted', self.run_('delete', '1,9', ok=False)); self.assertEqual(len(self.vault()['m']), 1)
    def test_one_comes_while_closing(self):
        self.run_('make'); self.add(); calls = []
        def late(v):
            calls.append(1)
            if len(calls) == 2: self.add()
        self.S['late'] = late; self.assertIn('1 more came', self.run_('close', 1, ok=False)); self.assertEqual(len(self.vault()['m']), 2); self.S['late'] = None; self.assertIn('2 deleted', self.run_('close', 2))
    def test_past_every_proxy(self):
        bad = 'http://127.0.0.1:9'; self.run_('make', env={k: bad for k in ('http_proxy', 'https_proxy', 'HTTP_PROXY', 'HTTPS_PROXY', 'all_proxy')} | {'no_proxy': '', 'NO_PROXY': ''})
    def test_the_real_server_is_refused(self):
        home, d = self.t / 'home', self.t / 'copy'; home.mkdir(); d.mkdir(); p = d / 'lane.py'; shutil.copy(HERE / 'lane.py', p)
        go = lambda *a: subprocess.run([sys.executable, p, *a], capture_output=True, text=True, env={**os.environ, 'HOME': str(home), 'https_proxy': f'http://127.0.0.1:{self.s.server_port}', 'HTTPS_PROXY': f'http://127.0.0.1:{self.s.server_port}'}).stdout
        self.assertFalse((HERE / 'allowed.json').exists()); self.assertIn('no licence', go('make'))
        for a, say in (({}, 'no licence'), ({'licence': 'x', 'server': 'https://dev.send.sgraph.ai', 'program': '0' * 64}, 'not the program'), ({'licence': 'x', 'server': 'https://other.invalid', 'program': '0' * 64}, 'no licence')):
            (d / 'allowed.json').write_text(json.dumps(a)); self.assertIn(say, go('make'))
        self.assertFalse((home / '.sw-secret').exists()); self.assertEqual(self.S['log'], [])
        self.assertIn('never uses the real folder', go('--test', '1', str(home / '.sw-secret/lane'), 'make')); self.assertIn('never uses the real folder', go('--test', '1', str(home), 'make'))


WORDS = 'the made up neighbour asked a blue assistant to water nine small plants on Tuesday'
class GuardTest(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp()); self.o = self.t / 'opened/ab'; self.o.mkdir(parents=True); self.r = self.t / 'repo'; self.r.mkdir(); self.g('init', '-q', '-b', 'dev'); self.commit('old.md', 'An old text of ours, which says nothing.\n'); self.g('branch', 'base')
        (self.o / '01.md').write_text(WORDS + '\n'); (self.o / '02.txt').write_text('five quite short made words'); (self.o / '03.png').write_bytes(b'\x89PNG made up bytes of a picture\0\xff'); (self.o / '04.txt').write_text('yes')
        (self.o / 'record.json').write_text(json.dumps({'app': 'Some App', 'own': 'one line\nand the second line of a longer made up answer', 'files': [{'as': '01.md', 'name': 'plants-of-the-neighbour.md'}]}))
    def tearDown(self): shutil.rmtree(self.t)
    def g(self, *a): subprocess.run(['git', '-C', self.r, '-c', 'user.name=x', '-c', 'user.email=x@x.invalid', '-c', 'commit.gpgsign=false', *a], check=True, capture_output=True)
    def commit(self, name, data, message='a change'):
        p = self.r / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data if isinstance(data, bytes) else data.encode()); self.g('add', '-A'); self.g('commit', '-q', '-m', message)
    def guard(self, folder=None):
        r = subprocess.run([sys.executable, HERE / 'guard.py', '--test', folder or self.t, self.r, 'base'], capture_output=True, text=True); out = r.stdout + r.stderr
        for w in ('neighbour', 'plants', 'quite', 'longer', 'Traceback', 'zebra'): self.assertNotIn(w, out)
        return r.returncode, out
    def stops(self, *a, **k): self.commit(*a, **k); self.assertEqual(self.guard()[0], 1)

    def test_nothing_copied(self):
        self.commit('new.md', 'Item 1 was read on 31 December. A neighbour, a blue door, and nine other words that are ours.'); c, out = self.guard(); self.assertEqual(c, 0, out); self.assertIn('1 commits compared', out); self.assertIn('1 closed files', out); self.assertIn('very short texts', out)
    def test_eight_words_across_lines_and_marks(self): self.stops('new.md', '> The made-up *neighbour*\n> asked a BLUE\n> assistant, to water')
    def test_seven_words_are_not_enough(self): self.commit('new.md', 'made up neighbour asked a blue assistant and then'); self.assertEqual(self.guard()[0], 0)
    def test_a_short_text(self): self.stops('new.md', 'They wrote "five quite short made words" to us.')
    def test_an_answer_inside_json(self): self.stops('new.md', 'line and the second line of a longer made')
    def test_in_the_message(self): self.stops('new.md', 'ours', message='note: ' + WORDS)
    def test_the_name_of_a_file(self): self.stops('new.md', 'see Plants-of-the-neighbour.md')
    def test_as_a_path(self): self.stops('plants-of-the-neighbour.md', 'ours')
    def test_a_whole_picture(self): self.stops('x.png', (self.o / '03.png').read_bytes())
    def test_in_a_zip(self):
        with zipfile.ZipFile(self.t / 'z.zip', 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('a.md', WORDS)
        self.stops('z.zip', (self.t / 'z.zip').read_bytes())
    def test_his_zip(self):
        with zipfile.ZipFile(self.o / '05.closed', 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('a.md', 'another long line that only stands inside of his closed ZIP')
        self.stops('new.md', 'long line that only stands inside of his closed')
    def test_taken_out_again_still_stands_in_the_history(self): self.commit('new.md', WORDS); self.commit('new.md', 'ours'); c, out = self.guard(); self.assertEqual(c, 1); self.assertIn('1 of 2', out)
    def test_the_branch(self): self.g('checkout', '-q', '-b', 'five-quite-short-made-words'); self.assertEqual(self.guard()[0], 1)
    def test_what_stood_there_before(self):
        self.commit('ours.md', WORDS); self.g('branch', '-f', 'base'); self.commit('ours.md', WORDS + '. More of ours.'); self.assertEqual(self.guard()[0], 0)
    def test_the_name_on_the_key_card(self): (self.t / 'pinned.json').write_text(json.dumps({'name': 'Zebra laptop'})); self.stops('new.md', 'It came from the zebra laptop.')
    def test_a_card_and_nothing_opened_yet(self): shutil.rmtree(self.t / 'opened'); (self.t / 'pinned.json').write_text(json.dumps({'name': 'Zebra laptop'})); self.stops('new.md', 'ours', message='for Zebra-Laptop')
    def test_a_short_string(self): self.stops('new.md', 'They used Some App for it.')
    def test_a_short_string_in_a_zip(self):
        with zipfile.ZipFile(self.t / 'z.zip', 'w', zipfile.ZIP_DEFLATED) as z: z.writestr('a.md', 'five quite short made words')
        self.stops('z.zip', (self.t / 'z.zip').read_bytes())
    def test_the_fields_of_a_record_are_not_his(self): self.commit('new.md', 'the files and the app', message='own'); self.assertEqual(self.guard()[0], 0)
    def test_a_word_that_we_use_already(self): self.commit('ours.md', 'We tried Some App before.'); self.g('branch', '-f', 'base'); self.commit('new.md', 'Some App again, and yes.'); self.assertEqual(self.guard()[0], 0)
    def test_fetched_and_not_opened(self):
        (self.t / 'messages').mkdir(); (self.t / 'messages/0001.txt').write_text('x'); self.assertEqual(self.guard()[0], 0)
        shutil.rmtree(self.t / 'opened'); c, out = self.guard(); self.assertEqual(c, 1); self.assertIn('nothing is in opened/', out); (self.t / 'opened').mkdir(); self.assertEqual(self.guard()[0], 1)
    def test_no_folder(self): c, out = self.guard(self.t / 'none'); self.assertEqual(c, 0); self.assertIn('nothing was compared', out)
    def test_no_answer_is_a_stop(self): self.g('branch', '-D', 'base'); self.assertEqual(self.guard()[0], 1)


class OneWay(unittest.TestCase):
    def test_the_same_places(self):
        """lane.py, open.mjs and guard.py mean the same folders."""
        home = Path(tempfile.mkdtemp()); env = {**os.environ, 'HOME': str(home)}
        try:
            js = json.loads(subprocess.run(['node', HERE / 'open.mjs', '--paths'], capture_output=True, text=True, env=env).stdout); say = lambda m, x: subprocess.run([sys.executable, '-B', '-c', f'import {m}; print({x})'], capture_output=True, text=True, env=env, cwd=HERE).stdout.strip()
            lane = say('lane', 'lane.REAL'); self.assertEqual(lane, f'{home}/.sw-secret/lane'); self.assertEqual(lane, say('guard', 'guard.REAL')); self.assertEqual(js, {'messages': f'{lane}/messages', 'opened': f'{lane}/opened', 'pinned': f'{lane}/pinned.json'})
        finally: shutil.rmtree(home)

    @unittest.skipUnless(os.environ.get('TRY_TREE'), 'NOT RUN: name a checkout of Site__Tool__RiskMandate-Try in TRY_TREE')
    def test_the_whole_way(self):
        """199 pieces of junk and one good try: lane.py, then reader.mjs through open.mjs, then guard.py. All keys are made up here."""
        L = LaneTest(); L.setUp(); home = L.t / 'home'; tree = L.t / 'tree'; shutil.copytree(os.environ['TRY_TREE'], tree, ignore=shutil.ignore_patterns('.git')); env = {**os.environ, 'HOME': str(home)}
        try:
            (L.t / 'make.mjs').write_text(MAKE); made = subprocess.run(['node', L.t / 'make.mjs', tree, home], capture_output=True, text=True); self.assertEqual(made.returncode, 0, made.stderr); m = json.loads(made.stdout); un = base64.b64decode
            L.run_('make'); L.add(80, os.urandom(900)); L.add(1, un(m['other'])); L.add(1, un(m['good'])); L.add(1, un(m['old'])); L.add(117, b'junk'); L.run_('token'); lane = home / '.sw-secret/lane'
            go = lambda *a: subprocess.run(a, capture_output=True, text=True, env=env); op = L.t / 'op'; op.mkdir(); shutil.copy(HERE / 'open.mjs', op); opened = lambda: go('node', op / 'open.mjs', tree); (op / 'passed.json').write_text(json.dumps({'tree': git_tree(tree, L.t / 'git')}))
            def over(): shutil.rmtree(lane / 'messages', ignore_errors=True); shutil.copytree(L.f / 'messages', lane / 'messages')
            L.run_('fetch', 'first', 60); over(); r = opened(); self.assertEqual(r.returncode, 0, r.stderr); self.assertIn('NOT ONE IS HIS', r.stdout); junk = re.search(r'not signed by his key: (.*)', r.stdout)[1]; self.assertEqual(junk, ','.join(map(str, range(1, 61))))
            self.assertIn('done: 60 deleted', L.run_('delete', junk)); L.run_('fetch', 'first', 60); over(); r = opened(); self.assertIn('\nsigned by his key: 82\n', r.stdout); self.assertIn('\nask him: 83', r.stdout); self.assertNotIn('NOT ONE', r.stdout); self.assertIn('1 tries', r.stdout)
            junk = re.search(r'not signed by his key: (.*)', r.stdout)[1]; self.assertEqual(len(junk.split(',')), 58); self.assertNotIn('Zebra', r.stdout + r.stderr); self.assertNotIn('made up answer', r.stdout + r.stderr); self.assertIn('done: 58 deleted, 82 wait', L.run_('delete', junk))
            G = GuardTest(); G.setUp()
            try:
                for text, code in (('nothing of it', 0), ('this is a long made up answer that nobody else has written', 1)):
                    G.commit('new.md', text); r = go(sys.executable, HERE / 'guard.py', G.r, 'base'); self.assertEqual(r.returncode, code, r.stdout)
            finally: G.tearDown()
            with open(tree / 'site/app/parts.mjs', 'a') as f: f.write(' ')
            r = opened(); self.assertEqual(r.returncode, 1); self.assertEqual(r.stdout, ''); self.assertIn('not the tree that security passed', r.stderr)
        finally: L.tearDown()

    def test_only_the_tree_that_was_passed(self):
        """OM1. The tree is made up; its reader.mjs leaves a mark when it runs. git itself says the right number."""
        t = Path(tempfile.mkdtemp()); tree = t / 'tree'; op = t / 'op'; op.mkdir(); shutil.copy(HERE / 'open.mjs', op); mark = t / 'ran'; home = t / 'home'; (home / '.sw-secret').mkdir(parents=True); (home / '.sw-secret/bundle.json').write_text('{"fingerprint": "x:y"}')
        go = lambda *a: subprocess.run(['node', op / 'open.mjs', *a], capture_output=True, text=True, env={**os.environ, 'HOME': str(home)})
        try:
            for name, text in {'tools/reader.mjs': f"import fs from 'node:fs'; import '../site/a.mjs'; fs.writeFileSync('{mark}', '')", 'site/a.mjs': '', 'site/a/b.txt': 'b', 'site/a-b': 'x', 'site/a0/\u00e9.txt': 'y', 'run.sh': 'z'}.items(): p = tree / name; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(text)
            os.chmod(tree / 'run.sh', 0o755); os.symlink('run.sh', tree / 'link'); (tree / 'empty').mkdir(); (tree / '.git').mkdir(); (tree / '.git/config').write_text('not looked at')
            def no(say):
                for a in ((tree,), ('--check', tree)): r = go(*a); self.assertEqual((r.returncode, r.stdout), (1, '')); self.assertIn(say, r.stderr); self.assertFalse(mark.exists())
            no('no tree is named'); (op / 'passed.json').write_text('{"tree": "x"}'); no('no tree is named'); (op / 'passed.json').write_text(json.dumps({'tree': '0' * 40})); no('not the tree')
            (op / 'passed.json').write_text(json.dumps({'tree': git_tree(tree, t / 'git')})); r = go('--check', tree); self.assertEqual(r.returncode, 0, r.stderr); self.assertFalse(mark.exists())
            go(tree); self.assertTrue(mark.exists()); mark.unlink()          # the right tree does run
            (tree / 'site/a.mjs').write_text(' '); no('not the tree'); (tree / 'site/a.mjs').write_text(''); self.assertEqual(go('--check', tree).returncode, 0)
            (tree / 'node_modules').mkdir(); (tree / 'node_modules/x.js').write_text('more'); no('not the tree'); shutil.rmtree(tree / 'node_modules'); os.chmod(tree / 'run.sh', 0o644); no('not the tree'); os.chmod(tree / 'run.sh', 0o755); (tree / 'site/a-b').unlink(); no('not the tree')
        finally: shutil.rmtree(t)


def git_tree(tree, at):
    """What git itself says, from a repository somewhere else."""
    g = lambda *a: subprocess.run(['git', '-c', 'core.autocrlf=false', f'--git-dir={at}', f'--work-tree={tree}', *a], check=True, capture_output=True, text=True, cwd=tree).stdout.strip()
    keep = Path(tree) / '.git'; aside = Path(str(at) + '-aside'); had = keep.exists(); had and keep.rename(aside)
    try: g('init', '-q'); g('add', '-A', '-f'); return g('write-tree')
    finally: had and aside.rename(keep)


MAKE = r"""
import fs from 'node:fs'; import path from 'node:path'; import { pathToFileURL } from 'node:url'; import { generateKeyPairSync, createPublicKey, createHash } from 'node:crypto'
const [tree, home] = process.argv.slice(2), at = f => import(pathToFileURL(path.join(tree, f))), s = crypto.subtle
const pub = k => k.publicKey.export({ type: 'spki', format: 'der' }), pem = k => k.publicKey.export({ type: 'spki', format: 'pem' }), sha = b => createHash('sha256').update(b).digest('hex')
const mine = generateKeyPairSync('rsa', { modulusLength: 4096 }), sign = generateKeyPairSync('ec', { namedCurve: 'P-256' }), fp = 'sha256:' + sha(pub(mine)).slice(0, 16)
const conf = path.join(tree, 'site/app/config.mjs'); fs.writeFileSync(conf, fs.readFileSync(conf, 'utf8').replace(/encrypt: '[0-9a-f]{64}'/, `encrypt: '${sha(pub(mine))}'`).replace(/sign: '[0-9a-f]{64}'/, `sign: '${sha(pub(sign))}'`))
const put = (f, d) => { fs.mkdirSync(path.dirname(path.join(home, f)), { recursive: true, mode: 0o700 }); fs.writeFileSync(path.join(home, f), d, { mode: 0o600 }) }
put('.sw-secret/bundle.json', JSON.stringify({ v: 1, encrypt: pem(mine), sign: pem(sign), fingerprint: fp })); put('.sw-secret/sgit-pass', 'made up\n')
put(`.sg-send/keys/${fp.replace(':', '_')}/private_key.pem`, mine.privateKey.export({ type: 'pkcs8', format: 'pem', cipher: 'aes-256-cbc', passphrase: 'made up' }))
const E = await at('site/assets/feedback/envelope.mjs'), C = await at('site/api/v0.1.3/send/send-crypto.js'), P = await at('site/app/parts.mjs'), send = { crypto: C }
const EC = { name: 'ECDSA', namedCurve: 'P-256' }, his = await s.generateKey(EC, true, ['sign', 'verify']), other = await s.generateKey(EC, true, ['sign', 'verify'])
const to = { encryptKey: await s.importKey('spki', pub(mine), { name: 'RSA-OAEP', hash: 'SHA-256' }, true, ['encrypt']) }, id = '0123456789abcdef0123456789abcdef', now = Date.now()
put('.sw-secret/lane/pinned.json', JSON.stringify({ name: 'Zebra laptop', made: now - 40 * 864e5, fingerprint: 'x', signing_fingerprint: 'x', encrypt: '', sign: Buffer.from(await s.exportKey('spki', his.publicKey)).toString('base64') }))
const text = P.recordText({ id, at: now, picture: { id: 'one-job', sha256: '0'.repeat(64) }, app: 'made up', model: 'made up', chat: '', device: '', way: '', own: 'this is a long made up answer that nobody else has written', change: '', far: '' }, [])
const one = (signer, at) => E.seal({ send, signer, to, record: E.record({ on: P.ON, w: 1, h: 1, text, now: at }) })
console.log(JSON.stringify({ good: await one(his, now), other: await one(other, now), old: await one(his, now - 35 * 864e5) }))
"""


if __name__ == '__main__': unittest.main()
