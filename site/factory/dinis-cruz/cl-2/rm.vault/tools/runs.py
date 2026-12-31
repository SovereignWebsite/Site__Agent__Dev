#!/usr/bin/env python3
"""Takes runs into a folder of a vault, at exactly the hash that was read, and makes the index. Apache 2.0.
No network, no key: it reads git and files, and never sees a vault key. Needs Python 3.9 and git.

  python3 -I runs.py hash  <folder>                        the hash of a folder, by skill-hash/1
  python3 -I runs.py scan  <folder> <known.json>                     look for what may never be public; the rules are below
  python3 -I runs.py in    <runs.json> <vault> <clones> <known.json> <record.json>
                                                           scan and copy in each run that is not there, hash before and after
  python3 -I runs.py index <runs.json> <vault> <known.json> <record.json>
                                                           scan and write README.md and runs.json at the top of the vault
  python3 -I runs.py check <vault>                         every run against runs.json, and nothing else is there

One wrong hash or one finding, and nothing of the whole group is copied. A finding names the file, the line and the rule,
and never the words. known.json holds the made-up people, the other words with a capital, and the numbers and hashes that
somebody has looked at. The scan sees patterns: a lower bound. Pictures are only looked at for hidden data. Security reads all.

skill-hash/1: SHA-256 of the lines "<SHA-256 of the file>  <path>\\n", sorted by the bytes of the path."""
import datetime, hashlib, io, json, os, re, stat, struct, subprocess, sys, tarfile
from pathlib import Path

NAME = re.compile(r"[A-Za-z0-9._+@=, ()-]+")
RUN = re.compile(r"[a-z]+/\d{4}-\d{2}-\d{2}__[a-z0-9-]+")
HEX = re.compile(r"[0-9a-f]{64}")
OURS = {"README.md", "runs.json"}


def files_of(folder):
    folder = Path(folder)
    if folder.is_symlink() or not folder.is_dir(): raise ValueError(f"not a folder: {folder}")
    out, seen = [], set()
    for base, dirs, names in os.walk(folder):
        if not dirs and not names: raise ValueError(f"an empty folder: {base}")
        for n in dirs + names:
            full = Path(base) / n; rel = full.relative_to(folder).as_posix(); mode = os.lstat(full).st_mode
            if not NAME.fullmatch(n): raise ValueError(f"unusual characters in a name: {rel!r}")
            if rel.lower() in seen: raise ValueError(f"two names that differ only in capitals: {rel!r}")
            seen.add(rel.lower())
            if n in names:
                if not stat.S_ISREG(mode): raise ValueError(f"not a plain file: {rel!r}")
                out.append((rel, full.read_bytes()))
            elif stat.S_ISLNK(mode): raise ValueError(f"a link: {rel!r}")
    return sorted(out, key=lambda f: f[0].encode())


def digest(files):
    return hashlib.sha256("".join(f"{hashlib.sha256(b).hexdigest()}  {p}\n" for p, b in files).encode()).hexdigest()


RULES = [(n, re.compile(p, re.I if i else 0)) for n, i, p in [
    ("a mail address", 1, r"[a-z0-9._%+-]+@(?!(?:[a-z0-9-]+\.)*example\.(?:com|org|net)\b)[a-z0-9-]+(?:\.[a-z0-9-]+)*\.[a-z]{2,}"),
    ("a phone number", 0, r"(?<![\w.])(?:\+|00)\d[\d ()-]{7,}\d|(?<![\w.:-])0\d{2,4}[ -]\d{3,4}[ -]?\d{3,4}(?![\w-])|(?<![\w.:-])(?:9[1236]\d|2\d\d)[ .-]\d{3}[ .-]?\d{3}(?![\w-])|(?<![\w.:-])9[1236]\d{7}(?![\w-])|\(\d{3}\) ?\d{3}[ .-]\d{4}\b"),
    ("a postal address", 1, r"\b\d{1,4}[a-z]?,? (?:[a-z]+ ){1,3}(?:street|road|avenue|lane|square|drive)\b|\b(?:rua|avenida|largo|travessa) (?:d[aeo]s? )?[a-z]+|\b[a-z]{1,2}\d[a-z\d]? \d[a-z]{2}\b|\b\d{4}-\d{3}\b"),
    ("a key block", 0, r"-----BEGIN [A-Z ]+-----"),
    ("a vault key", 1, r"sgit_(?:private|public)_\w+|\b[a-z0-9_-]{16,}:[a-z0-9]{8}\b"),
    ("a key or a token", 0, r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\bgh[pousr]_\w{20,}|\bgithub_pat_\w{20,}|\b(?:sk|pk|rk)[-_][\w-]{16,}|\bAIza[\w-]{30,}|\bxox[a-z]-[\w-]{10,}|\beyJ[\w-]{10,}\.[\w-]{10,}|(?i:\bbearer\s+[\w.-]{16,})"),
    ("a long secret", 0, r"(?<![\w/+-])(?=[\w/+-]*\d)(?=[\w/+-]*[A-Za-z])[A-Za-z0-9+/_-]{32,}={0,2}(?![\w/+-])"),
    ("a session", 1, r"claude\.ai/(?:code|chat|share)/|chatgpt\.com/(?:c|share)/|\bsession_\w{10,}|\bcse_\w{10,}"),
    ("a private address of a network", 0, r"\b(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))(?:\.\d{1,3}){2,3}\b")]]
HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff\U000e0000-\U000e007f]")
WORD = re.compile(r"(?<![\w])[^\W\d_a-zß-öø-ÿ]\w*(?:['\u2019-]\w+)*")


def picture_faults(p, b):
    """Every part of a WebP or PNG that is not on the short list is refused, a colour profile too: it can hold text.
    What the picture shows, only a reader sees."""
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        i, parts = 12, []
        while i + 8 <= len(b): n = struct.unpack("<I", b[i+4:i+8])[0]; parts.append(b[i:i+4]); i += 8 + n + n % 2
        if i != len(b): return ["bytes after the end of the picture"]
        return [f"hidden data in a picture: {x.decode('latin1').strip()}" for x in parts if x not in (b"VP8 ", b"VP8L", b"VP8X", b"ALPH", b"ANIM", b"ANMF")]
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        i, out = 8, []
        while i + 12 <= len(b):
            n = struct.unpack(">I", b[i:i+4])[0]; t = b[i+4:i+8]; i += 12 + n
            if t not in (b"IHDR", b"PLTE", b"IDAT", b"IEND", b"tRNS", b"gAMA", b"cHRM", b"sRGB", b"pHYs"): out.append(f"hidden data in a picture: {t.decode('latin1')}")
            if t == b"IEND": break
        return out + (["bytes after the end of the picture"] if i != len(b) else [])
    return ["not a text, and not a WebP or PNG picture"]


def scan(files, known):
    """(file, line, rule) for each finding. Never the words that were found."""
    words = set(known["people"]) | set(known["words"]); seen = set(known["looked_at"]); out = []
    for p, b in files:
        try: text = b.decode("utf-8")
        except UnicodeDecodeError: text = None
        if text is None or "\0" in text:
            out += [(p, 0, f) for f in picture_faults(p, b)]; continue
        for n, line in enumerate(text.split("\n"), 1):
            for rule, rx in RULES:
                if any(m.group(0) not in seen for m in rx.finditer(line)): out.append((p, n, rule))
            if HIDDEN.search(line): out.append((p, n, "a hidden sign"))
            if any(re.sub(r"['\u2019]s$", "", m.group(0)) not in words for m in WORD.finditer(line)): out.append((p, n, "a name or a word with a capital that nobody has looked at"))
    return out


def gate(what, files, known_path, record, looked=None, wanted=None):
    """Scan, and write the result down, good or bad. looked: the same files without the hashes that a list is made of."""
    raw = Path(known_path).read_bytes(); found = scan(looked or files, json.loads(raw))
    if wanted and digest(files) != wanted: found.insert(0, ("the folder", 0, f"another hash than the one that was read, {wanted}"))
    rec = Path(record)
    old = json.loads(rec.read_text()) if rec.exists() else []
    old.append({"what": what, "hash": digest(files), "files": len(files), "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "scan": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "known": hashlib.sha256(raw).hexdigest(),
                "result": "nothing found" if not found else "stopped", "findings": [f"{p}:{n} {r}" for p, n, r in found]})
    rec.write_text(json.dumps(old, indent=1) + "\n")
    return found


def load(path):
    runs = json.loads(Path(path).read_text())["runs"]
    for r in runs:
        if not RUN.fullmatch(r["path"]): raise ValueError(f"not <person>/<date>__<what>: {r['path']!r}")
        if not HEX.fullmatch(r["hash"]): raise ValueError(f"no full hash: {r['path']}")
        if not all(r["read_by"].get(k) for k in ("who", "when", "where")): raise ValueError(f"no yes with its source: {r['path']}")
        if not re.fullmatch(r"[0-9a-f]{40}", r["source"]["commit"]): raise ValueError(f"no full commit id: {r['path']}")
    if len({r["path"] for r in runs}) != len(runs): raise ValueError("the same run twice")
    return runs


def from_git(clone, commit, path):
    """The files of one folder, as they are in that commit: never the files of a working copy."""
    tar = subprocess.run(["git", "-C", str(clone), "archive", "--format=tar", f"{commit}:{path}"], check=True, capture_output=True).stdout
    out = []
    for m in tarfile.open(fileobj=io.BytesIO(tar)):
        if m.isdir(): continue
        if not m.isfile() or m.name.startswith("/") or ".." in m.name.split("/"): raise ValueError(f"not a plain file: {m.name!r}")
        out.append((m.name, tarfile.open(fileobj=io.BytesIO(tar)).extractfile(m.name).read()))
    seen = {}                                        # the names too, before anything is copied
    for p, _ in out:
        parts = p.split("/")
        for i, n in enumerate(parts, 1):
            whole = "/".join(parts[:i])
            if not NAME.fullmatch(n): raise ValueError(f"unusual characters in a name: {whole!r}")
            if seen.setdefault(whole.lower(), whole) != whole: raise ValueError(f"two names that differ only in capitals: {whole!r}")
    return sorted(out, key=lambda f: f[0].encode())


def take_in(ledger, vault, clones, known, record):
    todo, faults = [], []
    for r in load(ledger):
        dest = Path(vault) / r["path"]
        if dest.exists():
            if digest(files_of(dest)) != r["hash"]: raise ValueError(f"already in the vault, with another hash: {r['path']}")
            continue
        s = r["source"]; files = from_git(Path(clones) / s["repo"].split("/")[1], s["commit"], s["path"])
        faults += [f"{r['path']}/{p}:{n} {rule}" for p, n, rule in gate(r["path"], files, known, record, wanted=r["hash"])]
        todo.append((r, dest, files))
    if faults: raise ValueError("refused, nothing copied. Found:\n  " + "\n  ".join(faults))
    for r, dest, files in todo:                      # only when every run is right
        for p, b in files:
            (dest / p).parent.mkdir(parents=True, exist_ok=True); (dest / p).write_bytes(b)
        if digest(files_of(dest)) != r["hash"]: raise ValueError(f"changed while it was copied: {r['path']}")
        print(f"in: {r['path']}  {r['hash']}")
    print(f"{len(todo)} taken in")


def index(ledger, vault, known, record):
    data = json.loads(Path(ledger).read_text()); runs = sorted(load(ledger), key=lambda r: (r["path"].split("/")[1], r["path"]))
    cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
    rows = [f"| {r['path'].split('/')[1][:10]} | [{cell(r['who'])}]({r['path']}/README.md) | {cell(r['tried'])} | {cell(r['line'])} | `{r['hash'][:16]}` |" for r in runs]
    text = data["top"].rstrip() + "\n\n| Date | Who, made up | Tried | The one line | Hash |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n\n" + data["bottom"].rstrip() + "\n"
    new = [("README.md", text.encode()), ("runs.json", Path(ledger).read_bytes())]
    ids = {r["hash"] for r in runs} | {r["hash"][:16] for r in runs} | {r["source"]["commit"] for r in runs}      # what the list itself is made of
    own = [(p, re.sub("|".join(sorted(ids, key=len, reverse=True)), "", b.decode()).encode()) for p, b in new]
    found = gate("the index", new, known, record, own)
    if found: raise ValueError("refused, no index written. The scan found:\n  " + "\n  ".join(f"{p}:{n} {r}" for p, n, r in found))
    for p, b in new: (Path(vault) / p).write_bytes(b)
    print(f"index of {len(runs)} runs. The two files to be read: " + digest([(n, (Path(vault) / n).read_bytes()) for n in sorted(OURS)]))


def check(vault):
    vault = Path(vault); runs = load(vault / "runs.json"); bad = 0
    for r in runs:
        got = digest(files_of(vault / r["path"])) if (vault / r["path"]).is_dir() else "is missing"
        bad += got != r["hash"]; print(f"{'the same ' if got == r['hash'] else 'DIFFERENT'}  {r['path']}  {got}")
    known = tuple(r["path"] + "/" for r in runs)
    for f in sorted(p for p in vault.rglob("*") if p.is_file()):
        rel = f.relative_to(vault).as_posix()
        if rel.split("/")[0] != ".sg_vault" and rel not in OURS and not rel.startswith(known): bad += 1; print(f"NOT IN THE LIST  {rel}")
    print(f"{len(runs)} runs, {bad} faults"); return bad


if __name__ == "__main__":
    cmd, args = (sys.argv + [""])[1], sys.argv[2:]
    if (cmd, len(args)) not in {("hash", 1), ("scan", 2), ("in", 5), ("index", 4), ("check", 1)}: sys.exit(__doc__)
    try:
        if cmd == "hash": print(digest(files_of(args[0])))
        elif cmd == "scan":
            found = scan(files_of(args[0]), json.loads(Path(args[1]).read_text()))
            for p, n, rule in found: print(f"{p}:{n} {rule}")
            print(f"{digest(files_of(args[0]))}  {len(found)} findings"); sys.exit(bool(found))
        elif cmd == "in": take_in(*args)
        elif cmd == "index": index(*args)
        elif check(args[0]): sys.exit(1)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as e: sys.exit(f"stopped: {e}")
