#!/usr/bin/env python3
"""lane.py: makes, empties and closes the one private lane that cl-2.rm.evidence@dinis reads. DRAFT: to be read by security at its hash first.

    lane.py make          a new lane: its keys are made here and written to files, and its number is printed (the number is public)
    lane.py token         a new token that adds; the old one is tried, and has to be refused
    lane.py count         how many messages wait. Each gets a number of ours: 1, 2, 3
    lane.py fetch N       fetches what is new, if no more than N wait (never above 60, or above 100 MB here). One file for each message, as tools/reader.mjs wants them
    lane.py fetch first N     the N oldest that are not here yet, N up to 60, however many wait
    lane.py fetch only 1,5-9  these numbers, up to 60. More than 60 under the token of now: both want a new token first, so that no more junk comes in
    lane.py delete 1,5-9  deletes these for good, in the lane and here. "delete all N": only when exactly N wait
    lane.py close N       only when exactly N wait: nobody can add, all are deleted, the lane goes, then the keys here

It prints numbers, "done" and "failed", and the number of the lane. Never an answer of the server, a key, a token, or a word of a message:
a listing repeats the token. A key is never on a command line. Nothing is read of what a message says: it is locked, and this program can not open it.

The real server is refused until allowed.json, beside this file, names the licence and the hash of exactly this program.
For a test:  lane.py --test PORT FOLDER <command>   speaks to 127.0.0.1 only, past every proxy, and never uses the real folder.
What else the server may ask for is not in this program. Python only, nothing from outside."""
import base64, hashlib, json, os, re, secrets, stat, sys, time, urllib.error, urllib.request
from pathlib import Path

SERVER, REAL = 'https://dev.send.sgraph.ai', Path.home() / '.sw-secret' / 'lane'
ID, INBOX, FILE = re.compile(r'[a-z0-9]{24}'), re.compile(r'[0-9a-f]{16,128}'), re.compile(r'\d{13}_[0-9a-f]{24}\.enc')
KEYS = ('vault', 'write-key', 'list-key', 'token', 'token.new')
MOST, TRIES = 32 * 1024 * 1024, 5
CAP, SIZE = 60, 100_000_000          # one fetch: never when more messages wait than CAP, and it stops before SIZE bytes are here


class Stop(Exception):
    """Its words are ours, and are printed."""


class Refused(Stop):
    def __init__(self, code, plain): super().__init__(f'failed: the server said {code}'); self.code, self.plain = code, plain


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None


def listed(text):
    """1,5-9 as numbers."""
    out = set()
    for part in text.split(','):
        a, _, b = part.partition('-'); a, b = int(a), int(b or a)
        if b - a > 100_000: raise Stop('failed: too many numbers')
        out |= set(range(a, b + 1))
    return sorted(out)


def short(numbers):
    """Numbers as 1, 5-9."""
    out = []
    for n in sorted(numbers):
        if out and out[-1][1] == n - 1: out[-1][1] = n
        else: out.append([n, n])
    return ', '.join(str(a) if a == b else f'{a}-{b}' for a, b in out)


def sha(text): return hashlib.sha256(text.encode()).hexdigest()


class Lane:
    def __init__(self, server, folder, opener, wait=1.0):
        self.server, self.dir, self.opener, self.wait = server, folder, opener, wait
        self.messages, self.index = folder / 'messages', folder / 'index.json'

    # files
    def folder(self):
        os.umask(0o077); self.messages.mkdir(parents=True, exist_ok=True, mode=0o700)
        for d in (self.dir, self.messages):
            s = d.lstat()
            if not stat.S_ISDIR(s.st_mode) or s.st_mode & 0o077 or s.st_uid != os.getuid(): raise Stop('failed: the folder of the lane is open to others')

    def has(self, name): return os.path.lexists(self.dir / name)

    def put(self, path, data):
        """A new file, mode 600. It never writes over one that is there."""
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
        with os.fdopen(fd, 'wb') as f: f.write(data.encode() if isinstance(data, str) else data); f.flush(); os.fsync(f.fileno())

    def get(self, name):
        try: fd = os.open(self.dir / name, os.O_RDONLY | os.O_NOFOLLOW)
        except OSError: raise Stop('failed: a file of the lane is not there') from None
        with os.fdopen(fd) as f:
            if os.fstat(fd).st_mode & 0o077: raise Stop('failed: others can read a file of the lane')
            text = f.read()
        if not (ID if name == 'vault' else INBOX).fullmatch(text): raise Stop('failed: a file of the lane is damaged')
        return text

    def key(self, name, make):
        if not self.has(name): self.put(self.dir / name, make())
        return self.get(name)

    def numbers(self):
        return json.loads(self.index.read_text()) if self.index.exists() else {'next': 1, 'items': {}}

    def keep(self, book):
        new = self.dir / 'index.new'; new.unlink(missing_ok=True); self.put(new, json.dumps(book)); os.replace(new, self.index)

    # the server
    def ask(self, method, path, body, headers=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        kind = 'application/octet-stream' if isinstance(body, bytes) else 'application/json'
        r = urllib.request.Request(self.server + path, data, {'Content-Type': kind, 'User-Agent': 'lane', **(headers or {})}, method=method)
        try:
            with self.opener.open(r, timeout=60) as a:
                if a.status != 200: raise Refused(a.status, False)
                raw = a.read(MOST + 1)
        except urllib.error.HTTPError as e:
            try: plain = 'detail' in json.loads(e.read(100_000))          # the server's own refusal, not one on the way to it
            except Exception: plain = False
            raise Refused(e.code, plain) from None
        except Stop: raise
        except Exception: raise Stop('failed: no answer') from None
        try: answer = json.loads(raw) if len(raw) <= MOST else None
        except ValueError: answer = None
        if not isinstance(answer, dict): raise Stop('failed: an answer that this program does not know')
        return answer

    def post(self, what, body, key):
        head = {'x-sgraph-vault-enum-key': self.get('list-key')} if key == 'list' else {'x-sgraph-vault-write-key': self.get('write-key')} if key == 'write' else {}
        return self.ask('POST', f'/api/vault/append/{what}/{self.get("vault")}', body, head)

    def set(self, anchors):
        """Who may add, and who may list. Only hashes go to the server here, not the token."""
        if self.post('configure', {'append_anchors': anchors, 'enum_key_hash': sha(self.get('list-key'))}, 'write').get('status') != 'configured': raise Stop('failed: not set')

    def refused(self, token):
        """The old token, tried with one byte. Every try has to be refused by the server itself."""
        for n in range(TRIES):
            if n: time.sleep(self.wait)
            try: self.post('write', {'append_token': token, 'payload': 'AA=='}, None)
            except Refused as e:
                if e.code in (403, 404) and e.plain: continue
                raise
            raise Stop('failed: THE OLD TOKEN IS STILL TAKEN. One made-up message of one byte was added by this try. Do not count the token as changed')

    def waiting(self):
        """What waits, as (inbox, file). The inbox is the token, so nothing of this is ever printed."""
        out, after = [], None
        while True:
            a = self.post('list', {'limit': 200, **({'after_file_id': after} if after else {})}, 'list'); got = a.get('entries')
            if a.get('status') != 'ok' or not isinstance(got, list): raise Stop('failed: an answer that this program does not know')
            for e in got:
                if not (isinstance(e, dict) and INBOX.fullmatch(str(e.get('inbox'))) and FILE.fullmatch(str(e.get('file_id')))): raise Stop('failed: an answer that this program does not know')
                out.append((e['inbox'], e['file_id']))
            if not a.get('truncated'): return out
            if not got or (after and got[-1]['file_id'] <= after) or len(out) > 100_000: raise Stop('failed: the listing does not end')
            after = got[-1]['file_id']

    def numbered(self):
        """Gives each message that waits its number. A number is never used again."""
        book, here = self.numbers(), self.waiting(); known = {tuple(v): int(k) for k, v in book['items'].items()}
        for m in here:
            if m not in known: known[m] = book['next']; book['items'][str(book['next'])] = list(m); book['next'] += 1
        self.keep(book)
        return {known[m]: m for m in here}

    def purge(self, some):
        inboxes = {}
        for box, name in some: inboxes.setdefault(box, []).append(name)
        for box, names in inboxes.items():
            for i in range(0, len(names), 100):
                if self.post('purge', {'folder': 'pending', 'inbox': box, 'file_ids': names[i:i + 100]}, 'write').get('status') != 'ok': raise Stop('failed: not deleted')
        if set(self.waiting()) & set(some): raise Stop('failed: something is still there after the delete')

    def local(self, numbers):
        book = self.numbers()
        for n in numbers: (self.messages / f'{n:04d}.txt').unlink(missing_ok=True); book['items'].pop(str(n), None)
        self.keep(book)

    # the six commands
    def make(self):
        if self.has('ready'): raise Stop('failed: there is a lane already')
        vault = self.key('vault', lambda: ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(24)))
        write = self.key('write-key', lambda: secrets.token_hex(32)); self.key('list-key', lambda: secrets.token_hex(32)); token = self.key('token', lambda: secrets.token_hex(32))
        if self.ask('PUT', f'/api/vault/write/{vault}/lane', b'lane', {'x-sgraph-vault-write-key': write}).get('status') != 'completed': raise Stop('failed: not made')
        self.set([sha(token)])
        if self.waiting(): raise Stop('failed: the new lane is not empty')
        self.put(self.dir / 'ready', ''); return f'done: lane {vault}, 0 messages'

    def token(self):
        self.made(); old, new = self.get('token'), self.key('token.new', lambda: secrets.token_hex(32))
        self.set([sha(new)]); self.refused(old); os.replace(self.dir / 'token.new', self.dir / 'token'); return f'done: a new token. The old one was refused {TRIES} times'

    def count(self):
        self.made(); all_ = self.numbered(); new = [n for n in all_ if not (self.messages / f'{n:04d}.txt').exists()]
        return f'{len(all_)} wait, {len(new)} not fetched' + (f'. Numbers: {short(all_)}' if all_ else '')

    def fetch(self, most=None, first=None, only=None):
        self.made(); all_ = self.numbered(); got = 0; there = lambda n: (self.messages / f'{n:04d}.txt').exists()
        if most is not None:
            most = min(most, CAP)
            if len(all_) > most: raise Stop(f'stopped: {len(all_)} wait, and that is more than {most}. Nothing was fetched. Next: a new token, then "fetch first" or "fetch only"')
            some = sorted(all_)
        else:
            if (first if only is None else len(only)) > CAP: raise Stop(f'stopped: no more than {CAP} in one go. Nothing was fetched')
            now = self.get('token')
            if sum(box == now for box, _ in all_.values()) > CAP: raise Stop('stopped: a new token first, so that no more can come in. Nothing was fetched')
            if only and [n for n in only if n not in all_]: raise Stop('stopped: a number that does not wait in the lane. Nothing was fetched')
            some = only if only is not None else [n for n in sorted(all_) if not there(n)][:first]
        here = sum(f.stat().st_size for f in self.messages.iterdir())
        for n in some:
            (box, name), to = all_[n], self.messages / f'{n:04d}.txt'
            if there(n): continue
            files = self.post('fetch', {'inbox': box, 'file_ids': [name]}, 'list').get('files')          # one at a time: an answer has a limit
            try: text = files[0]['content']; right = files[0]['file_id'] == name and base64.b64decode(text, validate=True)
            except Exception: right = False
            if not right: raise Stop(f'failed at number {n}, after {got}')
            if here + len(text) > SIZE: raise Stop(f'stopped at number {n}, after {got}: more than {SIZE // 1_000_000} MB would be here. Read what is here, and delete by number')
            self.put(to, text); here += len(text); got += 1
        return f'done: {got} fetched'

    def delete(self, numbers=None, exactly=None):
        self.made(); all_ = self.numbered()
        if numbers is None: self.right(all_, exactly); numbers = sorted(all_)
        if [n for n in numbers if n not in all_]: raise Stop('stopped: a number that does not wait in the lane. Nothing was deleted')
        self.purge([all_[n] for n in numbers]); self.local(numbers); return f'done: {len(numbers)} deleted, {len(self.waiting())} wait'

    def close(self, exactly):
        self.made(); all_ = self.numbered(); self.right(all_, exactly)
        self.set([]); self.refused(self.get('token')); left = self.waiting(); late = len(left) - len(all_)
        if late > 0: raise Stop(f'stopped: {late} more came while it was closing. Nobody can add any more, and nothing was deleted. Count again')
        self.purge(left); vault = self.get('vault')
        if self.ask('DELETE', f'/api/vault/destroy/{vault}', {'vault_id': vault}, {'x-sgraph-vault-write-key': self.get('write-key')}).get('status') != 'deleted': raise Stop('failed: the lane is empty, and still there')
        for f in self.messages.iterdir(): f.unlink()
        for name in (*KEYS, 'index.json', 'ready'): (self.dir / name).unlink(missing_ok=True)
        rest = [say for name, say in (('opened', 'what was opened'), ('pinned.json', 'the pinned key')) if self.has(name)]
        return f'done: {len(left)} deleted, the lane is closed, and its keys here are gone' + (f'. STILL HERE, to delete by hand, and to write the date down: {" and ".join(rest)}' if rest else '')

    def made(self):
        if not self.has('ready'): raise Stop('failed: there is no lane')

    @staticmethod
    def right(all_, exactly):
        if len(all_) != exactly: raise Stop(f'stopped: {len(all_)} wait, and not {exactly}. Nothing was deleted')


def allowed():
    """The licence, and the hash that security read. Without both, no request goes out."""
    try: a = json.loads((Path(__file__).resolve().parent / 'allowed.json').read_text())
    except Exception: raise Stop('stopped: no licence is named, so the real server is not asked') from None
    if not (isinstance(a, dict) and a.get('licence') and a.get('server') == SERVER): raise Stop('stopped: no licence is named, so the real server is not asked')
    if a.get('program') != hashlib.sha256(Path(__file__).read_bytes()).hexdigest(): raise Stop('stopped: this is not the program that was read')


def main(args):
    if args[:1] == ['--test']:
        if len(args) < 4 or not args[1].isdigit(): raise Stop('--test PORT FOLDER <command>')
        folder = Path(args[2]).resolve(); server, handlers, wait = f'http://127.0.0.1:{int(args[1])}', [urllib.request.ProxyHandler({})], 0
        if folder == REAL.resolve() or REAL.resolve() in folder.parents or folder in REAL.resolve().parents: raise Stop('stopped: a test never uses the real folder')
        args = args[3:]
    else: allowed(); server, folder, handlers, wait = SERVER, REAL, [], 2.0
    lane = Lane(server, folder, urllib.request.build_opener(NoRedirect, *handlers), wait); lane.folder(); what, rest = args[0] if args else '', args[1:]
    if what in ('make', 'token', 'count') and not rest: return getattr(lane, what)()
    if what in ('fetch', 'close') and len(rest) == 1 and rest[0].isdigit(): return getattr(lane, what)(int(rest[0]))
    if what == 'delete' and len(rest) == 2 and rest[0] == 'all' and rest[1].isdigit(): return lane.delete(exactly=int(rest[1]))
    some = len(rest) > 0 and re.fullmatch(r'\d{1,9}(-\d{1,9})?(,\d{1,9}(-\d{1,9})?)*', rest[-1])
    if what == 'fetch' and len(rest) == 2 and rest[0] == 'first' and rest[1].isdigit(): return lane.fetch(first=int(rest[1]))
    if what == 'fetch' and len(rest) == 2 and rest[0] == 'only' and some: return lane.fetch(only=listed(rest[1]))
    if what == 'delete' and len(rest) == 1 and some: return lane.delete(numbers=listed(rest[0]))
    raise Stop('make | token | count | fetch N | fetch first N | fetch only 1,5-9 | delete 1,5-9 | delete all N | close N')


if __name__ == '__main__':
    try: print(main(sys.argv[1:]))
    except Stop as e: print(e); sys.exit(1)
    except BaseException as e: print(f'failed: {type(e).__name__}'); sys.exit(1)          # no words of the error, and no trace: they can hold a key
