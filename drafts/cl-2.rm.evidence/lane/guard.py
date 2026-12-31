#!/usr/bin/env python3
"""guard.py: before a push, compares every commit that is not on the server yet with what came through the lane. DRAFT.

    guard.py REPOSITORY [BASE]      BASE is origin/dev if it is not named

It stops (exit 1) when a commit has eight words in a row, a whole short text of up to seven words, a whole file, the name of a file, or
the name on the key card that came through the lane: in a file, in the name of a file, in the message, in the name of the branch. It prints how many
commits it stopped at and their numbers, and never the words. What stood in the same file before the commit does not count.
A text of up to three words, and a name, count only from four letters on, and only when they stand nowhere in the repository at BASE:
else every "yes" and every name of an app would stop it. It says how many it left out for that.
It also stops when messages were fetched and nothing is in opened/: then it would compare with nothing. open.mjs writes there.
It does NOT find words that were told in another way, words inside a picture, a PDF or another closed file.
When it can not look at something, it stops too. Python and git only."""
import hashlib, io, json, os, re, subprocess, sys, zipfile
from pathlib import Path

REAL, RUN, SHORT = Path.home() / '.sw-secret' / 'lane', 8, 4          # the folder of lane.py; open.mjs writes opened/ and pinned.json in it
OURS = re.compile(r'\d{2}\.(md|txt|json|png|jpg|webp|closed)|record\.json')          # the names that reader.mjs gives
FRAME = ('v', 'kind', 'picture', 'files', 'as', 'type')          # of record.json: ours, not his


class Stop(Exception): pass


def words(text): return re.findall(r'\w+', text.casefold())
def runs(w, n): return {hashlib.sha256('\0'.join(w[i:i + n]).encode()).digest() for i in range(len(w) - n + 1)}
def strings(x):
    if isinstance(x, str): yield x
    elif isinstance(x, dict):
        for k, v in x.items(): yield k; yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)


def texts(data):
    """The texts in a file: as it stands, and the strings of a JSON (there a line end is written as \\n)."""
    try: t = data.decode('utf-8')
    except UnicodeDecodeError: return []
    if '\0' in t: return []
    try: return [t, *strings(json.loads(t))]
    except (ValueError, RecursionError): return [t]


class Private:
    def __init__(self, folder=None, known=lambda text: False):
        self.long, self.short, self.files, self.names, self.unread, self.tiny, self.known = set(), {}, set(), set(), 0, 0, known
        if not folder: return
        for f in sorted((folder / 'opened').rglob('*')):
            if f.is_symlink(): raise Stop('a link in the folder')
            if f.is_file(): self.add(f.name, f.read_bytes())
        card = folder / 'pinned.json'
        if card.exists():
            try: who = json.loads(card.read_text())['name']; assert isinstance(who, str)
            except Exception: raise Stop('a pinned key that can not be read') from None
            self.few(words(who))

    def few(self, w):
        """A text of a few words. Up to three words have to be rare: long enough, and nowhere in the repository yet."""
        if not w: return
        if len(w) < SHORT and (len(''.join(w)) < 4 or self.known(' '.join(w))): self.tiny += 1; return
        self.short.setdefault(len(w), set()).update(runs(w, len(w)))

    def add(self, name, data, deep=0):
        if not OURS.fullmatch(name): self.name(name)
        if len(data) >= 16: self.files.add(hashlib.sha256(data).digest())
        found = texts(data)
        if name == 'record.json' and found:
            try:
                j = json.loads(data)
                for f in j.get('files', []): self.name(f.get('name', ''))
                found = [found[0], *(t for x in (j, *j.get('files', [])) for k, v in x.items() if k not in FRAME for t in strings(v))]          # his words, not the names of the fields
            except (ValueError, AttributeError, TypeError): raise Stop('a record that can not be read') from None
        for t in found:
            w = words(t)
            if len(w) >= RUN: self.long |= runs(w, RUN)
            else: self.few(w)
        if data[:4] == b'PK\x03\x04' and deep < 3:
            try:
                with zipfile.ZipFile(io.BytesIO(data)) as z:
                    if sum(i.file_size for i in z.infolist()) > 200_000_000: raise Stop('a ZIP that is too large')
                    for i in z.infolist():
                        if not i.is_dir(): self.add(Path(i.filename).name, z.read(i), deep + 1)
            except (zipfile.BadZipFile, RuntimeError, NotImplementedError): self.unread += 1
        elif not found: self.unread += 1

    def name(self, name):
        name = str(name).strip().casefold()
        if len(Path(name).stem) < 4 or self.known(name): self.tiny += bool(name)
        else: self.names.add(name)

    def hit(self, new, old=''):
        """True when `new` holds something of the folder that `old` did not hold."""
        a, b = words(new), words(old)
        if runs(a, RUN) & self.long - runs(b, RUN): return True
        if any(runs(a, n) & s - runs(b, n) for n, s in self.short.items()): return True
        a, b = new.casefold(), old.casefold()
        return any(n in a and n not in b for n in self.names)


def git(repo, *a):
    r = subprocess.run(['git', '-C', str(repo), *a], capture_output=True)
    if r.returncode: raise Stop('git could not answer')
    return r.stdout


def blob(repo, h): return b'' if not int(h, 16) else git(repo, 'cat-file', 'blob', h)


def bad(repo, commit, private):
    if private.hit(git(repo, 'log', '-1', '--format=%an%n%ae%n%B', commit).decode('utf-8', 'replace')): return True
    parts = git(repo, 'diff-tree', '-r', '-m', '--root', '--no-commit-id', '--no-renames', '-z', commit).split(b'\0')
    for head, path in zip(parts[::2], parts[1::2]):
        mode, was, now = head.decode().lstrip(':').split()[1:4]
        if private.hit(path.decode('utf-8', 'replace').replace('/', ' / ')): return True
        if mode == '160000' or not int(now, 16): continue          # another repository, or a file taken out
        new, old = blob(repo, now), blob(repo, was)
        if hashlib.sha256(new).digest() in private.files: return True
        if private.hit('\n'.join(texts(new)), '\n'.join(texts(old))): return True
        if new[:4] == b'PK\x03\x04':
            inside = Private(); inside.add('x', new)
            if inside.files & private.files or inside.long & private.long or any(s & private.short.get(n, set()) for n, s in inside.short.items()): return True
    return False


def main(repo, base='origin/dev', folder=REAL):
    opened = (folder / 'opened').is_dir() and any((folder / 'opened').iterdir())
    if not opened and (folder / 'messages').is_dir() and any((folder / 'messages').iterdir()): raise Stop('messages were fetched, and nothing is in opened/')
    if not opened and not (folder / 'pinned.json').exists(): return 0, 'nothing of his is here, so nothing was compared'
    git(repo, 'rev-parse', '--verify', f'{base}^{{commit}}')
    def known(text):
        r = subprocess.run(['git', '-C', str(repo), 'grep', '-qiF', '-f', '-', base], input=text.encode(), capture_output=True)          # not on the command line
        if r.returncode > 1: raise Stop('git could not answer')
        return r.returncode == 0
    private = Private(folder, known)
    commits = git(repo, 'rev-list', '--reverse', f'{base}..HEAD').decode().split(); stopped = [c[:7] for c in commits if bad(repo, c, private)]
    if private.hit(git(repo, 'rev-parse', '--abbrev-ref', 'HEAD').decode()): stopped.append('the name of the branch')
    if stopped: return 1, f'STOP: something from the lane is in {len(stopped)} of {len(commits)}: {", ".join(stopped)}. Do not push. Take it out of the history, not only out of the file'
    return 0, f'{len(commits)} commits compared, nothing copied was found. Not looked into: {private.unread} closed files and pictures, {private.tiny} very short texts or names, too common to compare. Retold words are never found'


if __name__ == '__main__':
    try:
        a = sys.argv[1:]; folder = REAL
        if a[:1] == ['--test']: folder, a = Path(a[1]), a[2:]
        if not 1 <= len(a) <= 2: raise Stop('guard.py REPOSITORY [BASE]')
        code, say = main(Path(a[0]), *a[1:], folder=folder)
    except Stop as e: code, say = 1, f'STOP: not compared, {e}'
    except BaseException as e: code, say = 1, f'STOP: not compared, {type(e).__name__}'          # no words of the error: they can hold his
    print(say); sys.exit(code)
