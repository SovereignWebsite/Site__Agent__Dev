#!/usr/bin/env python3
"""The scan and the check, tried with made-up things only. No network. Apache 2.0.   python3 -B try-scan.py ../tools
Needs Pillow, to make a WebP picture. The numbers, names and keys here belong to nobody."""
import contextlib, copy, hashlib, importlib.util, io, json, os, struct, subprocess, sys, tempfile, zlib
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
text("a card number, an account number", "4111 1111 1111 1111", "4111-1111-1111-1111", "5555555555554444", "gb82 west 1234 5698 7654 32", "GB82WEST12345698765432 is it", "de89 3704 0044 0532 0130 00 please")
text("other long numbers", "1234 5678 9012 3456", "ab12 cd34 ef56 ab12 cd34 ef56", "1165129 and 48650 and 357446", stop=False)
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
    y = {"who": "one", "when": "2026-12-31T00:00:00Z", "where": "here"}
    whole = {"top": "The", "bottom": "The", "groups": [{"runs": [runs.digest(runs.files_of(r))], "yes": {**y, "words": "yes", "event": "01234567-89ab-cdef-0123-456789abcdef"}}],
             "runs": [{"path": "ada/2026-12-31__a", "hash": runs.digest(runs.files_of(r)), "who": "Ada", "tried": "a", "line": "a", "made_up": "all", "played_by": "nobody", "version": "none", "not_tried": "all",
                       "source": {"repo": "x/y", "commit": "0" * 40, "path": "a"}, "read_by": y, "second_yes": {**y, "who": "two"}}]}
    json.dump(whole, open(t / "l.json", "w"))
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

    # what the list has to say, before anything is copied
    c = t / "clones/y/a"; c.mkdir(parents=True); (c / "README.md").write_text("one\n"); (t / "clones/y/b").mkdir(); (t / "clones/y/b/README.md").write_text("two\n")
    git = lambda *a: subprocess.run(["git", "-C", str(c.parent), "-c", "user.name=x", "-c", "user.email=x@example.org", "-c", "commit.gpgsign=false", *a], check=True, capture_output=True, text=True).stdout.strip()
    git("init", "-q"); git("add", "."); git("commit", "-qm", "x"); whole["runs"][0]["source"]["commit"] = git("rev-parse", "HEAD")
    second = copy.deepcopy(whole["runs"][0]); second.update(path="ada/2026-12-31__b", hash=runs.digest([("README.md", b"two\n")])); second["source"]["path"] = "b"
    whole["runs"].append(second); whole["groups"][0]["runs"].append(second["hash"]); turn = 0
    def takes(change):
        global turn
        turn += 1; d = copy.deepcopy(whole); change(d); l = t / "m.json"; l.write_text(json.dumps(d)); w = t / f"w{turn}"; w.mkdir()
        a = quiet(runs.take_in, l, w, t / "clones", t / "k.json", t / "rec.json")[0]; n = len(list(w.iterdir())); w2 = t / f"i{turn}"; w2.mkdir()
        b = quiet(runs.index, l, w2, t / "k.json", t / "rec.json")[0]; return a is None, n > 0, b is None, len(list(w2.iterdir())) > 0
    ok("a whole list: taken in, and an index", takes(lambda d: None), (True, True, True, True)); none = (False,) * 4
    for k in ("who", "tried", "line", "made_up", "played_by", "version", "not_tried", "read_by", "second_yes", "source"):
        ok(f"one run of two does not say {k}, or says nothing there: no copy, no index", (takes(lambda d: d["runs"][1].pop(k)), takes(lambda d: d["runs"][1].update({k: " "})), takes(lambda d: d["runs"][1].update({k: None}))), (none,) * 3)
    for k in ("who", "when", "where"): ok(f"a yes of security without {k}: no copy, no index", [takes(lambda d: d["runs"][1][q].update({k: ""})) for q in ("read_by", "second_yes")], [none] * 2)
    ok("both yeses of one reader: no copy, no index", takes(lambda d: d["runs"][1]["second_yes"].update(who="One ")), none)
    for k in ("who", "words", "when", "event", "where"): ok(f"a yes of the owner without {k}: no copy, no index", takes(lambda d: d["groups"][0]["yes"].pop(k)), none)
    ok("a time or an event that is none: no copy, no index", [takes(lambda d: d["groups"][0]["yes"].update(x)) for x in ({"when": "today"}, {"event": "1d081f12"})], [none] * 2)
    g = lambda d: d["groups"][0]
    for what, f in (("no groups at all", lambda d: d.pop("groups")), ("no yes of the owner", lambda d: g(d).pop("yes")), ("a run that the yes does not name", lambda d: g(d)["runs"].pop()), ("another hash than the one that the yes names", lambda d: g(d)["runs"].__setitem__(1, "0" * 64)),
                    ("a yes that names a run too many", lambda d: g(d)["runs"].append("0" * 64)), ("a run in two groups", lambda d: d["groups"].append(copy.deepcopy(g(d)))), ("a run that is gone and still there", lambda d: g(d).update(gone=[g(d)["runs"].pop()]))):
        ok(f"{what}: no copy, no index", takes(f), none)
    ok("a run that is gone, and named as gone: the rest is taken in", takes(lambda d: g(d).update(gone=[g(d)["runs"].pop()]) or d["runs"].pop()), (True, True, True, True))
    # the five cases that cl-3.security-accountant asked for (Site__Agent__Maestro a7a04cd): 1 post, 2 session, 3 picture, 4 a group, 5 the record
    text("1. a postal address, also with capitals and a post code", "221b baker street", "rua augusta 100", "Rua Augusta 100", "12 High Street, SW1A 1AA", "flat 2, 14 mill lane")
    text("1. NOT FOUND, so a reader looks: a postal address in small letters, in a form that the patterns do not know", "po box 123", "10115 berlin", stop=False)
    S1 = "session_01" + "AbCdEfGh" * 2 + "JkLmNp"
    text("2. a session, as a link and alone", f"https://claude.ai/code/{S1}", f"[run](https://claude.ai/code/{S1})", S1, f"see claude.ai/code/{S1}?x=1", f"HTTPS://CLAUDE.AI/CODE/{S1.upper()}")
    text("2. a session in small letters, which only the rule for sessions stops", "session_01" + "abcdefgh" * 2, "cse_01" + "abcdefgh" * 2, "see session_01" + "abcdefgh" * 2 + " there")
    from PIL import ImageDraw, PngImagePlugin
    def drawn(kind, words, **k):
        im = Image.new("RGB", (400, 60), "white"); ImageDraw.Draw(im).text((10, 20), words, fill="black"); o = io.BytesIO(); im.save(o, kind, **k); return o.getvalue()
    note = PngImagePlugin.PngInfo(); note.add_text("Author", "jane"); camera = Image.Exif(); camera[0x013B] = "jane"
    ok("3. a picture with an account name in its hidden data, as a program writes it: refused", [stops("a.png", drawn("PNG", "one", pnginfo=note)), stops("a.png", drawn("PNG", "one", exif=camera)), stops("a.webp", drawn("WEBP", "one", exif=camera))], [True] * 3)
    ok("3. NOT FOUND, so a reader looks at each picture: an account name or an address bar drawn in it", [stops("a.png", drawn("PNG", "jane@some-shop.co")), stops("a.webp", drawn("WEBP", f"claude.ai/code/{S1}"))], [False] * 2)
    leaks = {"mail": "jane@some-shop.co", "post": "12 high street", "session": f"https://claude.ai/code/{S1}", "phone": "07946 000 123", "name": "Roe", "password": "password: hunter2", "card": "4111 1111 1111 1111"}
    y3 = {"who": "one", "when": "2026-12-31T00:00:00Z", "where": "here"}
    for place in range(3):
        base = t / f"g{place}/y"; base.mkdir(parents=True); d3 = {"top": "The", "bottom": "The", "groups": [{"runs": [], "yes": {**y3, "words": "yes", "event": "01234567-89ab-cdef-0123-456789abcdef"}}], "runs": []}
        for n in range(3):
            (base / f"r{n}").mkdir(); body = "\n".join(leaks.values()) if n == place else f"one {n}"; (base / f"r{n}/README.md").write_text(body + "\n")
        g3 = lambda *a: subprocess.run(["git", "-C", str(base), "-c", "user.name=x", "-c", "user.email=x@example.org", "-c", "commit.gpgsign=false", *a], check=True, capture_output=True, text=True).stdout.strip()
        g3("init", "-q"); g3("add", "."); g3("commit", "-qm", "x"); c3 = g3("rev-parse", "HEAD")
        for n in range(3):
            h3 = runs.digest(runs.files_of(base / f"r{n}")); d3["groups"][0]["runs"].append(h3)
            d3["runs"].append({"path": f"ada/2026-12-31__r{n}", "hash": h3, "who": "Ada", "tried": "a", "line": "a", "made_up": "all", "played_by": "nobody", "version": "none", "not_tried": "all", "source": {"repo": "x/y", "commit": c3, "path": f"r{n}"}, "read_by": y3, "second_yes": {**y3, "who": "two"}})
        l3 = t / f"l{place}.json"; l3.write_text(json.dumps(d3)); v3 = t / f"v{place}"; v3.mkdir(); rec = t / f"rec{place}.json"
        got, said = quiet(runs.take_in, l3, v3, base.parent, t / "k.json", rec); written = rec.read_text() if rec.exists() else ""
        ok(f"4. a group of three, the bad run at place {place + 1}: nothing of the group is copied", (got is None, list(v3.iterdir())), (False, []))
        low = (written + said + str(got)).lower()
        ok("5. the record of that stop, and what is shown, name the rule and none of the words found", (d3["runs"][place]["hash"] in written, "mail" in written.lower(), [k for k, w in leaks.items() if w.lower() in low or w.split("/")[-1].lower() in low]), (True, True, []))
sys.exit(bool(bad))
