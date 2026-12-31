#!/usr/bin/env python3
"""Takes runs into a folder of a vault, at exactly the hash that was read, and makes the index. Apache 2.0.
No network, no key: it reads git and files, and never sees a vault key. Needs Python 3.9 and git, and Pillow to scan a WebP
picture: without it such a picture is refused.

  python3 -I runs.py hash  <folder>                        the hash of a folder, by skill-hash/1
  python3 -I runs.py scan  <folder> <known.json>                     look for what may never be public; the rules are below
  python3 -I runs.py in    <runs.json> <vault> <clones> <known.json> <record.json>
                                                           scan and copy in each run that is not there, hash before and after
  python3 -I runs.py index <runs.json> <vault> <known.json> <record.json>
                                                           scan and write README.md and runs.json at the top of the vault
  python3 -I runs.py check <vault> [<hash of the front page>]
                                                           every run against runs.json, the front page against both, and nothing
                                                           else is there. The hash is the one that index printed and security read;
                                                           for a vault with a README only, the SHA-256 of that README

One wrong hash or one finding, and nothing of the whole group is copied. A finding names the file, the line and the rule,
and never the words; a finding in a name of a file says "file 3", and not the name. known.json holds the made-up people, the other words with a capital, and the numbers and hashes that
somebody has looked at. The scan sees patterns: a lower bound. What a picture shows, no program sees. Security reads all.

runs.json has to hold, or nothing is copied and no index is written: for each run what is made up, who played it, on which version,
what was not tried, and two yeses of security; for each group the yes of the owner, and the hashes of exactly the runs that it covers:
  "groups": [{"runs": ["<hash>"], "gone": ["<hash of a run taken out since>"], "yes": {"who", "words", "when", "event", "where"}}]
  "runs": [{"path", "hash", "who", "tried", "line", "made_up", "played_by", "version", "not_tried",
            "source": {"repo", "commit", "path"}, "read_by": {"who", "when", "where"}, "second_yes": {"who", "when", "where"}}]
The program sees that the words are there, and not that they are true.

skill-hash/1: SHA-256 of the lines "<SHA-256 of the file>  <path>\\n", sorted by the bytes of the path."""
import datetime, hashlib, html, io, json, os, re, stat, struct, subprocess, sys, tarfile, unicodedata, zlib
from pathlib import Path
from urllib.parse import unquote

NAME = re.compile(r"[A-Za-z0-9._+@=, ()-]+")
RUN = re.compile(r"[a-z]+/\d{4}-\d{2}-\d{2}__[a-z0-9-]+")
HEX = re.compile(r"[0-9a-f]{64}")
TAIL = 32
MOMENT = re.compile(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?Z")
EVENT = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")
OURS = {"README.md", "runs.json"}


def names_right(names):
    """Only plain names, no two alike. The message says which one by its number: the name itself may be what nobody should see."""
    seen = {}
    for i, p in enumerate(sorted(names), 1):
        parts = p.split("/")
        for k, n in enumerate(parts, 1):
            whole = "/".join(parts[:k])
            if not NAME.fullmatch(n) or n.startswith("."): raise ValueError(f"unusual characters in a name, or a hidden file: file {i}")
            if seen.setdefault(whole.lower(), whole) != whole: raise ValueError(f"two names that differ only in capitals: file {i}")


def files_of(folder):
    folder = Path(folder)
    if folder.is_symlink() or not folder.is_dir(): raise ValueError(f"not a folder: {folder}")
    out = []
    for base, dirs, names in os.walk(folder):
        if not dirs and not names: raise ValueError(f"an empty folder in: {folder}")
        for n in dirs + names:
            full = Path(base) / n; mode = os.lstat(full).st_mode
            if stat.S_ISLNK(mode) or not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)): raise ValueError(f"a link, or not a plain file, in: {folder}")
            if n in names: out.append((full.relative_to(folder).as_posix(), full.read_bytes()))
    names_right([p for p, _ in out])
    return sorted(out, key=lambda f: f[0].encode())


def digest(files):
    return hashlib.sha256("".join(f"{hashlib.sha256(b).hexdigest()}  {p}\n" for p, b in files).encode()).hexdigest()


RULES = [(n, re.compile(p, re.I if i else 0)) for n, i, p in [
    ("a mail address", 1, r"[\w.%+-]+@(?!(?:[a-z0-9-]+\.)*example\.(?:com|org|net)(?![\w-]|\.\w))[\w-]+(?:\.[\w-]+)*\.[^\W\d_][\w-]+"),
    ("a phone number", 0, r"(?<![\w.])(?:\+|00)\d[\d ()-]{7,}\d|(?<![\w.:-])0\d{2,4}[ -]\d{3,4}[ -]?\d{3,4}(?![\w-])|(?<![\w.:-])(?:9[1236]\d|2\d\d)[ .-]\d{3}[ .-]?\d{3}(?![\w-])|(?<![\w.:-])9[1236]\d{7}(?![\w-])|\(\d{3}\) ?\d{3}[ .-]\d{4}\b|(?<![\w.:-])0\d{9,10}(?![\w-])|(?<![\w.:-])\d{3}[ .-]\d{3}[ .-]\d{4}(?![\w-])"),
    ("a postal address", 1, r"\b\d{1,4}[a-z]?,? (?:[a-z]+ ){1,3}(?:street|road|avenue|lane|square|drive|st|rd|ave|ln|sq)\b|\b(?:rua|avenida|largo|travessa) (?:d[aeo]s? )?[a-z]+|\b[a-z]{1,2}\d[a-z\d]? \d[a-z]{2}\b|\b\d{4}-\d{3}\b"),
    ("a key block", 0, r"-----BEGIN [A-Z ]+-----"),
    ("a vault key", 1, r"sgit_(?:private|public)_\w+|\b[a-z0-9_-]{16,}:[a-z0-9]{8}\b"),
    ("a key or a token", 0, r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b|\bgh[pousr]_\w{20,}|\bgithub_pat_\w{20,}|\b(?:sk|pk|rk)[-_][\w-]{16,}|\bAIza[\w-]{30,}|\bxox[a-z]-[\w-]{10,}|\beyJ[\w-]{10,}\.[\w-]{10,}|(?i:\bbearer\s+[\w.-]{16,})"),
    ("a long secret", 0, r"(?<![\w/+-])(?=[\w/+-]*\d)(?=[\w/+-]*[A-Za-z])[A-Za-z0-9+/_-]{32,}={0,2}(?![\w/+-])"),
    ("a session", 1, r"claude\.ai/(?:code|chat|share)/|chatgpt\.com/(?:c|share)/|\bsession_\w{10,}|\bcse_\w{10,}"),
    ("a password", 1, r"\b(?:password|passwd|passphrase|passcode|pwd|secret|api[ _-]?key|access[ _-]?token)\b[\"'*_`]*\s*[:=]\s*\S"),
    ("a comment that a page does not show", 0, r"<!--|-->"),
    ("data inside a link", 1, r"\bdata:[\w.+-]*(?:/[\w.+-]+)?[;,]"),
    ("an address of a network", 1, r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w]|\.\d)|(?<![\w:])(?:[0-9a-f]{1,4}:){4,7}[0-9a-f]{1,4}(?![\w:])|(?<![\w:])[0-9a-f:]+::[0-9a-f]+")]]
# Signs that nobody sees: every control, format, private and unknown sign, the variation selectors, and the letters that look empty.
EMPTY = set("\u034f\u115f\u1160\u17b4\u17b5\u180b\u180c\u180d\u180f\u2028\u2029\u2800\u3164\uffa0") | {chr(i) for i in (*range(0xfe00, 0xfe10), *range(0xe0100, 0xe01f0))}
hidden = lambda t: any(c in EMPTY or (c not in "\t\n" and unicodedata.category(c) in ("Cc", "Cf", "Co", "Cn", "Cs")) for c in t)
WORD = re.compile(r"[^\W\d_a-zß-öø-ÿ][^\W_]*(?:['\u2019-][^\W_]+)*")
TIME = re.compile(r"(?<![\w-])\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d(?:\.\d+)?)?Z(?!\w)")


def readings(line):
    """The line as it stands, and as a page or a link would show it."""
    out = [line]
    for _ in range(4):
        t = unicodedata.normalize("NFKC", unquote(html.unescape(out[-1])))
        if t == out[-1]: break
        out.append(t)
    return out


def webp_faults(b):
    i, parts = 12, []
    while i + 8 <= len(b):
        n = struct.unpack("<I", b[i+4:i+8])[0]; parts.append((b[i:i+4], b[i+8:i+8+n], i + 8))
        if n % 2 and b[i+8+n:i+9+n] != b"\0": return ["hidden data in a picture: between its parts"]
        i += 8 + n + n % 2
    if i != len(b) or struct.unpack("<I", b[4:8])[0] != len(b) - 8: return ["bytes after the end of the picture"]
    out = [f"hidden data in a picture: {t.decode('latin1').strip()}" for t, _, _ in parts if t not in (b"VP8 ", b"VP8L", b"VP8X", b"ALPH")]
    if out: return out
    kinds = [t for t, _, _ in parts]
    if kinds not in ([b"VP8 "], [b"VP8L"], [b"VP8X", b"VP8 "], [b"VP8X", b"VP8L"], [b"VP8X", b"ALPH", b"VP8 "]): return ["a picture with parts that do not belong together"]
    if kinds[0] == b"VP8X" and (len(parts[0][1]) != 10 or parts[0][1][0] & ~0x10 or parts[0][1][1:4] != b"\0\0\0"): return ["a picture whose head promises more than is there"]
    try: from PIL import Image
    except ImportError: return ["a WebP picture, and Pillow is not here to open it"]
    def pixels(x):
        with Image.open(io.BytesIO(x), formats=["WEBP"]) as im: im.load(); return im.size, im.convert("RGBA").tobytes()
    try: whole = pixels(b)
    except Exception: return ["a picture that does not open"]
    for t, d, at in parts:                           # the end of what is packed has to matter for what is seen
        if t == b"VP8X": continue
        end = at + len(d); cut = bytearray(b)
        for k in range(max(at, end - TAIL), end): cut[k] ^= 0xff
        try: same = pixels(bytes(cut)) == whole
        except Exception: same = False
        if same: return ["hidden data in a picture: after the pixels"]
    return []


def png_faults(b):
    i, parts = 8, []
    while i + 12 <= len(b):
        n = struct.unpack(">I", b[i:i+4])[0]; t, d = b[i+4:i+8], b[i+8:i+8+n]
        if b[i+8+n:i+12+n] != struct.pack(">I", zlib.crc32(t + d)): return ["a picture that does not open"]
        parts.append((t, d)); i += 12 + n
        if t == b"IEND": break
    if i != len(b): return ["bytes after the end of the picture"]
    size = {b"IHDR": 13, b"IEND": 0, b"gAMA": 4, b"cHRM": 32, b"sRGB": 1, b"pHYs": 9}
    out = [f"hidden data in a picture: {t.decode('latin1')}" for t, d in parts if t not in (*size, b"PLTE", b"IDAT", b"tRNS") or len(d) != size.get(t, len(d))]
    if out: return out
    kinds = [t for t, _ in parts]; first = lambda t: kinds.index(t) if t in kinds else -1
    if kinds[:1] != [b"IHDR"] or kinds[-1] != b"IEND" or b"IDAT" not in kinds or len(kinds) - kinds.count(b"IDAT") != len(set(kinds)) - 1 or set(kinds[first(b"IDAT"):-1]) != {b"IDAT"}:
        return ["a picture with parts that do not belong together"]
    w, h, bits, colour, pack, filt, lace = struct.unpack(">IIBBBBB", parts[0][1]); each = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(colour)
    if not (0 < w <= 20000 and 0 < h <= 20000 and each and bits in (1, 2, 4, 8, 16) and pack == filt == 0 and lace in (0, 1)): return ["a picture that does not open"]
    colours = dict(parts).get(b"PLTE", b""); clear = dict(parts).get(b"tRNS", b"")
    if (colour == 3) != bool(colours) or len(colours) % 3 or len(colours) > 3 << min(bits, 8) or len(clear) > {0: 2, 2: 6, 3: len(colours) // 3}.get(colour, 0): return ["hidden data in a picture: its colours"]
    row = lambda x: 1 + (x * bits * each + 7) // 8
    grids = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4), (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)] if lace else [(0, 0, 1, 1)]
    rows = [(row(x), y) for x, y in (((w - a + c - 1) // c, (h - o + e - 1) // e) for a, o, c, e in grids) if x > 0 and y > 0]
    want = sum(x * y for x, y in rows); z = zlib.decompressobj()
    try: raw = z.decompress(b"".join(d for t, d in parts if t == b"IDAT"), want + 1)
    except zlib.error: return ["a picture that does not open"]
    if len(raw) != want or not z.eof or z.unused_data or z.unconsumed_tail: return ["hidden data in a picture: after the pixels, or a picture that is not whole"]
    at = 0
    for x, y in rows:
        if any(v > 4 for v in raw[at:at + x * y:x]): return ["a picture that does not open"]
        at += x * y
    return []


def picture_faults(b):
    """Every part of a WebP or PNG that is not on the short list is refused, a colour profile too: it can hold text.
    The picture has to open, and nothing may be left over. What the picture shows, only a reader sees."""
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP": return webp_faults(b)
    if b[:8] == b"\x89PNG\r\n\x1a\n": return png_faults(b)
    return ["not a text, and not a WebP or PNG picture"]


CARD = re.compile(r"(?<![\w.-])\d(?:[ -]?\d){12,18}(?![\w-])")
ACCOUNT = re.compile(r"(?<![^\W_])[a-z]{2}\d{2}(?:[ -]?[a-z0-9]){11,30}(?![^\W_])", re.I)


def bank(line):
    """Numbers of cards and accounts, known by their own check digits, so that other long numbers do not stop a run."""
    out = []
    for m in CARD.finditer(line):
        d = [int(c) for c in re.sub(r"\D", "", m.group(0))][::-1]
        if sum(d[0::2]) + sum(sum(divmod(2 * x, 10)) for x in d[1::2]) and (sum(d[0::2]) + sum(sum(divmod(2 * x, 10)) for x in d[1::2])) % 10 == 0: out.append("a card number")
    for m in ACCOUNT.finditer(line):
        words = re.split(r"([ -])", m.group(0))
        for k in range(1, len(words) + 1, 2):        # words of the sentence may follow the number
            t = re.sub(r"[ -]", "", "".join(words[:k])).upper()
            if 15 <= len(t) <= 34 and int("".join(str(int(c, 36)) for c in t[4:] + t[:4])) % 97 == 1: out.append("an account number"); break
    return out


def line_faults(line, words, seen):
    for s in seen:
        if hidden(s): line = line.replace(s, "")     # a sign that somebody has looked at, an emoji say
    out = []
    for t in readings(line):
        out += [rule for rule, rx in RULES if any(m.group(0) not in seen for m in rx.finditer(t))]
        out += bank(t)
        if hidden(t): out.append("a sign that nobody sees")
        if any(m.group(0) not in words and re.sub(r"['\u2019]s$", "", m.group(0)) not in words for m in WORD.finditer(TIME.sub("", t))): out.append("a name or a word with a capital that nobody has looked at")
    return list(dict.fromkeys(out))


def scan(files, known):
    """(file, line, rule) for each finding. Never the words that were found, and not the name of a file when the name is the finding."""
    seen = set(known["looked_at"]); out = []
    words = set(known["people"]) | set(known["words"]); words |= {w for x in words for w in x.split("_") if w}
    for i, (p, b) in enumerate(files, 1):
        named = line_faults(p, words, seen) + [r for n in p.split("/") for r in line_faults(n.rsplit(".", 1)[0], words, seen)]
        if named: p = f"file {i}"; out += [(p, 0, f"in its name: {r}") for r in dict.fromkeys(named)]
        try: text = b.decode("utf-8")
        except UnicodeDecodeError: text = None
        if text is None or "\0" in text:
            out += [(p, 0, f) for f in picture_faults(b)]; continue
        for n, line in enumerate(text.split("\n"), 1): out += [(p, n, r) for r in line_faults(line, words, seen)]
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
    data = json.loads(Path(path).read_text()); runs = data["runs"]; hashes = [r["hash"] for r in runs]
    said = lambda d, *keys: isinstance(d, dict) and all(isinstance(d.get(k), str) and d[k].strip() for k in keys)
    moment = lambda d: bool(MOMENT.fullmatch(d["when"]))
    for r in runs:
        if not said(r, "path", "hash"): raise ValueError("a run without a path or a hash")
        if not RUN.fullmatch(r["path"]): raise ValueError(f"not <person>/<date>__<what>: {r['path']!r}")
        if not HEX.fullmatch(r["hash"]): raise ValueError(f"no full hash: {r['path']}")
        for k in ("who", "tried", "line", "made_up", "played_by", "version", "not_tried"):
            if not said(r, k): raise ValueError(f"it does not say {k}: {r['path']}")
        for k in ("read_by", "second_yes"):
            if not said(r.get(k), "who", "when", "where") or not moment(r[k]): raise ValueError(f"no yes with who, when and where, {k}: {r['path']}")
        if r["read_by"]["who"].strip().lower() == r["second_yes"]["who"].strip().lower(): raise ValueError(f"the two yeses are of one reader: {r['path']}")
        if not said(r.get("source"), "repo", "commit", "path") or not re.fullmatch(r"[0-9a-f]{40}", r["source"]["commit"]): raise ValueError(f"no source with a full commit id: {r['path']}")
    if len({r["path"] for r in runs}) != len(runs): raise ValueError("the same run twice")
    named = []
    for n, g in enumerate(data.get("groups") or [], 1):
        yes = g.get("yes")
        if not said(yes, "who", "words", "when", "event", "where") or not moment(yes) or not EVENT.fullmatch(yes["event"]): raise ValueError(f"no yes of the owner with its words, time and event: group {n}")
        here, gone = g.get("runs") or [], g.get("gone") or []
        if not here + gone or not all(isinstance(h, str) and HEX.fullmatch(h) for h in here + gone): raise ValueError(f"it does not name its runs by full hashes: group {n}")
        if set(here) - set(hashes) or set(gone) & set(hashes): raise ValueError(f"it names a run that the list does not have, or one that is gone and still there: group {n}")
        named += here + gone
    if len(set(named)) != len(named): raise ValueError("a run in two groups, or twice in one")
    if set(hashes) - set(named): raise ValueError("a run that no yes of the owner covers: " + ", ".join(r["path"] for r in runs if r["hash"] not in named))
    if len(set(hashes)) != len(hashes): raise ValueError("the same hash twice")
    return runs


def from_git(clone, commit, path):
    """The files of one folder, as they are in that commit: never the files of a working copy."""
    tar = subprocess.run(["git", "-C", str(clone), "archive", "--format=tar", f"{commit}:{path}"], check=True, capture_output=True).stdout
    out = []
    for m in tarfile.open(fileobj=io.BytesIO(tar)):
        if m.isdir(): continue
        if not m.isfile() or m.name.startswith("/") or ".." in m.name.split("/"): raise ValueError("a link, or not a plain file")
        out.append((m.name, tarfile.open(fileobj=io.BytesIO(tar)).extractfile(m.name).read()))
    names_right([p for p, _ in out])                 # before anything is copied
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


def front(data):
    runs = sorted(data["runs"], key=lambda r: (r["path"].split("/")[1], r["path"]))
    cell = lambda s: str(s).replace("|", "/").replace("\n", " ")
    rows = [f"| {r['path'].split('/')[1][:10]} | [{cell(r['who'])}]({r['path']}/README.md) | {cell(r['tried'])} | {cell(r['line'])} | `{r['hash'][:16]}` |" for r in runs]
    return data["top"].rstrip() + "\n\n| Date | Who, made up | Tried | The one line | Hash |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n\n" + data["bottom"].rstrip() + "\n"


def index(ledger, vault, known, record):
    runs = load(ledger); raw = Path(ledger).read_bytes()
    new = [("README.md", front(json.loads(raw)).encode()), ("runs.json", raw)]
    ids = {r["hash"] for r in runs} | {r["hash"][:16] for r in runs} | {r["source"]["commit"] for r in runs} | {g["yes"]["event"] for g in json.loads(raw)["groups"]} | {h for g in json.loads(raw)["groups"] for h in g.get("gone") or []}      # what the list itself is made of
    own = [(p, re.sub("|".join(sorted(ids, key=len, reverse=True)), "", b.decode()).encode()) for p, b in new]
    found = gate("the index", new, known, record, own)
    if found: raise ValueError("refused, no index written. The scan found:\n  " + "\n  ".join(f"{p}:{n} {r}" for p, n, r in found))
    for p, b in new: (Path(vault) / p).write_bytes(b)
    print(f"index of {len(runs)} runs. The two files to be read: " + digest(new))


def check(vault, wanted=None):
    vault = Path(vault); bad = 0; there = set(); runs = []
    def fault(t):
        nonlocal bad
        bad += 1; print(t)
    for base, dirs, names in os.walk(vault):         # what is there, without going through a link
        top = Path(base) == vault
        for n in dirs + names:
            full = Path(base) / n; rel = full.relative_to(vault).as_posix(); mode = os.lstat(full).st_mode
            if stat.S_ISLNK(mode) or not (stat.S_ISREG(mode) or stat.S_ISDIR(mode)): fault(f"A LINK, OR NOT A PLAIN FILE  {rel}")
            elif stat.S_ISREG(mode): there.add(rel)
        if top: dirs[:] = [d for d in dirs if d != ".sg_vault"]
        elif not dirs and not names: fault(f"AN EMPTY FOLDER  {Path(base).relative_to(vault).as_posix()}")
    if bad: print("stopped there"); return bad
    if "runs.json" in there:
        runs = load(vault / "runs.json"); data = json.loads((vault / "runs.json").read_text())
        for r in runs:
            try: got = digest(files_of(vault / r["path"]))
            except ValueError as e: got = str(e)
            bad += got != r["hash"]; print(f"{'the same ' if got == r['hash'] else 'DIFFERENT'}  {r['path']}  {got}")
        if "README.md" not in there or (vault / "README.md").read_bytes() != front(data).encode(): fault("DIFFERENT  README.md is not the front page that runs.json makes")
        page = digest([(n, (vault / n).read_bytes()) for n in sorted(OURS & there)])
    else:
        if there != {"README.md"}: fault("NO runs.json, and more or less than a README")
        page = hashlib.sha256((vault / "README.md").read_bytes()).hexdigest() if "README.md" in there else "is missing"
    known = tuple(r["path"] + "/" for r in runs)
    for rel in sorted(there):
        if rel not in OURS and not rel.startswith(known): fault(f"NOT IN THE LIST  {rel}")
    if wanted and page != wanted: fault("DIFFERENT  the front page is not the one that was read")
    print(f"the front page: {page}" + ("" if wanted else ", compared with nothing: give the hash that was read"))
    print(f"{len(runs)} runs, {bad} faults"); return bad


if __name__ == "__main__":
    cmd, args = (sys.argv + [""])[1], sys.argv[2:]
    if (cmd, len(args)) not in {("hash", 1), ("scan", 2), ("in", 5), ("index", 4), ("check", 1), ("check", 2)}: sys.exit(__doc__)
    try:
        if cmd == "hash": print(digest(files_of(args[0])))
        elif cmd == "scan":
            found = scan(files_of(args[0]), json.loads(Path(args[1]).read_text()))
            for p, n, rule in found: print(f"{p}:{n} {rule}")
            print(f"{digest(files_of(args[0]))}  {len(found)} findings"); sys.exit(bool(found))
        elif cmd == "in": take_in(*args)
        elif cmd == "index": index(*args)
        elif check(*args): sys.exit(1)
    except (ValueError, KeyError, OSError, subprocess.CalledProcessError) as e: sys.exit(f"stopped: {e}")
    except (TypeError, AttributeError): sys.exit("stopped: the list has not the form that is asked for")
