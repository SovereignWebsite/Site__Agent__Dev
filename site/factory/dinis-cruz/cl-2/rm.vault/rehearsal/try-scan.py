#!/usr/bin/env python3
"""The scan and the check, tried with made-up things only. No network. Apache 2.0.   python3 -B try-scan.py ../tools
Needs Pillow, to make a WebP picture. The numbers, names and keys here belong to nobody."""
import contextlib, hashlib, importlib.util, io, json, os, struct, sys, tempfile, zlib
from pathlib import Path
from PIL import Image

spec = importlib.util.spec_from_file_location("runs", Path(sys.argv[1]) / "runs.py"); runs = importlib.util.module_from_spec(spec); spec.loader.exec_module(runs)
KNOWN = {"people": ["Ada"], "words": ["The", "README", "Site__Agent", "Date", "Who", "Tried", "One", "Hash"], "looked_at": ["\u2714\ufe0f"]}; bad = 0


def ok(what, got, wanted):
    global bad
    bad += got != wanted; print("ok   " if got == wanted else "FAIL ", what, "" if got == wanted else f"(wanted {wanted}, got {got})")


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as o:
        try: r = f(*a)
        except (ValueError, KeyError, OSError, TypeError) as e: r = str(e) or "stopped"
    return r, o.getvalue()


def stops(name, data):
    try: return bool(runs.scan([(name, data)], KNOWN))
    except TypeError: return "error"


def text(what, *lines, stop=True):
    ok(f"{what}: {'found' if stop else 'let in'}", [stops("a.md", x.encode()) for x in lines], [stop] * len(lines))


# names of files
for what, n in (("a mail address", "jane.roe@some-shop.co.md"), ("a name", "Jane Roe.md"), ("a name in a folder", "Jane/a.md"), ("a phone number", "07946 000 123.md"), ("a token", "ghp_abcdefghijklmnopqrstuvwxyz012345.md")):
    f = quiet(runs.scan, [(n, b"one")], KNOWN)[0]
    ok(f"{what} in the name of a file: found, and not shown", (bool(f), any(w in str(f) for w in ("jane", "Jane", "7946", "ghp_"))), (True, False))
ok("plain names: let in", [stops(n, b"one") for n in ("README.md", "message-1.md", "what-ada-thought.md", "pictures/map.json")], [False] * 4)
with tempfile.TemporaryDirectory() as t:
    (Path(t) / "a").mkdir(); (Path(t) / "a/.hidden").write_text("x"); ok("a hidden file: refused", isinstance(quiet(runs.files_of, Path(t) / "a")[0], str), True)
# names in a text
text("a name beside a sign of Markdown, a digit or a small letter", "_Jane_", "__Roe__", "**Jane**", "1Jane", "a_Jane", "janeRoe", "caf\u00e9Roe")
text("a known name in the same places", "_Ada_", "__Ada__", "1Ada", "Ada's", "Site__Agent", stop=False)
# mail
text("a mail address", "jane@some-shop.co", "jane@example.com.real-shop.org", "jane@example.comx.org", "jane@m\u00fcller-shop.de", "jane%40some-shop.co", "jane&#64;some-shop.co", "jane&amp;#64;some-shop.co", "jane\uff20some-shop.co")
text("an address of example.com, .org or .net", "ada@example.com", "write to ada@mail.example.org.", stop=False)
# telephone and post
text("a phone number", "912 345 678", "912345678", "212 345 678", "(555) 123-4567", "+351 912 345 678", "020 7946 0999", "07946000123", "555-123-4567", "415.555.0123")
text("a date, a time, a version, a sum", "2026-12-31, 12:09 to 12:13, 1.41.34, 901 by 2000", "1,213,779 bytes, 2026-12-30T14:37:14Z", stop=False)
text("a postal address", "12 high street", "12 high st", "4 mill rd.", "sw1a 1aa")
# signs that nobody sees
text("a sign that nobody sees", *("a" + c + "b" for c in "\u200b\u202e\u2066\ufeff\u00ad\u034f\u061c\u180b\u180e\u3164\u2028\u2800\ufe0f\U000e0041\U000e0100\U000e01ef\ue000\x1b\x07\r\x7f"), "a&#8203;b", "a%E2%80%8Bb")
text("an emoji that somebody has looked at, and other letters", "\u2714\ufe0f done", "na\u00efve, \u00e9t\u00e9, \u4e00 x".replace("\u4e00 ", ""), "\u2714 done\tand on", stop=False)
# the rest
text("a password, a comment, data in a link, an address of a network", "password: hunter2", "**api_key** = abc", "<!-- one", "see data:text/html;base64,abcd", "at 203.0.113.7", "at 10.0.0.1:80", "2001:db8:0:0:0:0:0:1", "2001:db8::1")
text("the same words in a sentence", "the password is on paper", "the data: two lines", "at 12:30:45", stop=False)

# pictures
chunk = lambda t, d=b"": struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
def png(*more, idat=None, end=b"", w=2, h=2): return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + b"".join(more) + chunk(b"IDAT", zlib.compress(b"\0abcdef" * 2) if idat is None else idat) + chunk(b"IEND", end)
def made(kind, mode="RGB", **k):
    im = Image.new(mode, (40, 30)); im.putdata([tuple((x * y * (c + 3)) % 251 for c in range(len(mode))) for y in range(30) for x in range(40)]); o = io.BytesIO(); im.save(o, kind, **k); return o.getvalue()
def riff(parts): b = b"".join(t + struct.pack("<I", len(d)) + d + b"\0" * (len(d) % 2) for t, d in parts); return b"RIFF" + struct.pack("<I", len(b) + 4) + b"WEBP" + b
def parts(b):
    i, out = 12, []
    while i < len(b): n = struct.unpack("<I", b[i+4:i+8])[0]; out.append((b[i:i+4], b[i+8:i+8+n])); i += 8 + n + n % 2
    return out
W = b" some words that nobody should be able to put into a picture without being seen"
lossy, exact, clear = made("WEBP"), made("WEBP", lossless=True), made("WEBP", "RGBA"); vp8 = parts(lossy)[0][1]; vp8l = parts(exact)[0][1]
ok("whole pictures: let in", [stops("a.png", x) for x in (png(), made("PNG"), made("PNG", "RGBA"))] + [stops("a.webp", x) for x in (lossy, exact, clear)], [False] * 6)
for t in (b"tEXt", b"iTXt", b"eXIf", b"caBX", b"tIME", b"iCCP", b"prVt"): ok(f"PNG part {t.decode()}: refused", stops("a.png", png(chunk(t, b"1"))), True)
ok("PNG, words in other places: refused", [stops("a.png", x) for x in (png() + b"x", png(end=W), png(idat=zlib.compress(b"\0abcdef" * 2) + W), png(idat=zlib.compress(b"\0abcdef" * 2 + W)), png(idat=W), png(chunk(b"PLTE", W[:75])), png(chunk(b"gAMA", W)))], [True] * 7)
for t in (b"EXIF", b"XMP ", b"ICCP", b"ANMF"): ok(f"WebP part {t.decode().strip()}: refused", stops("a.webp", riff([(b"VP8 ", vp8), (t, b"00")])), True)
ok("WebP, words in other places: refused", [stops("a.webp", x) for x in (lossy + b"x", riff([(b"VP8 ", W)]), riff([(b"VP8 ", vp8 + W)]), riff([(b"VP8L", vp8l + W)]), riff([(b"VP8 ", vp8), (b"VP8 ", vp8)]))], [True] * 5)

# the check of a whole vault
with tempfile.TemporaryDirectory() as t:
    t = Path(t); v = t / "v"; (v / ".sg_vault").mkdir(parents=True); (v / "README.md").write_text("The first\n")
    h = hashlib.sha256(b"The first\n").hexdigest(); look = lambda w=None: quiet(*((runs.check, v, w) if w else (runs.check, v)))[0]
    ok("a vault with a README only: right, and with another hash wrong", (look(h), bool(look("0" * 64))), (0, True))
    (v / "x.md").write_text("x"); ok("a file beside that README: found", bool(look(h)), True); (v / "x.md").unlink()
    r = v / "ada/2026-12-31__a"; r.mkdir(parents=True); (r / "README.md").write_text("one\n")
    json.dump({"top": "The", "bottom": "The", "runs": [{"path": "ada/2026-12-31__a", "hash": runs.digest(runs.files_of(r)), "who": "Ada", "tried": "a", "line": "a", "source": {"repo": "x/y", "commit": "0" * 40, "path": "a"}, "read_by": {"who": "x", "when": "x", "where": "x"}}]}, open(t / "l.json", "w"))
    (t / "k.json").write_text(json.dumps(KNOWN)); said = quiet(runs.index, t / "l.json", v, t / "k.json", t / "rec.json")[1]; page = said.split()[-1] if said else "none"
    ok("a vault with a run: right", look(page), 0); keep = {n: (v / n).read_bytes() for n in ("README.md", "runs.json")}
    def after(what, do, undo): do(); ok(f"{what}: found", bool(look(page)), True); undo()
    back = lambda: [(v / n).write_bytes(b) for n, b in keep.items()]
    after("another README after the index", lambda: (v / "README.md").write_text("x"), back)
    after("another runs.json after the index", lambda: (v / "runs.json").write_bytes(keep["runs.json"] + b" "), back)
    def both(): d = json.loads(keep["runs.json"]); d["top"] = "x"; (v / "runs.json").write_text(json.dumps(d)); (v / "README.md").write_text(runs.front(d) if hasattr(runs, "front") else "x")
    after("both changed so that they fit each other", both, back)
    after("a link to a folder", lambda: os.symlink(t, v / "l"), lambda: (v / "l").unlink()); after("a link to nothing", lambda: os.symlink("none", v / "l"), lambda: (v / "l").unlink())
    after("an empty folder", lambda: (v / "e").mkdir(), lambda: (v / "e").rmdir()); after("a file too many", lambda: (v / "ada/x").write_text("x"), lambda: (v / "ada/x").unlink())
    ok("and all put back: right", look(page), 0)
sys.exit(bool(bad))
