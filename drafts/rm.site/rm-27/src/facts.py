#!/usr/bin/env python3
"""Reads every public page of the site and writes facts.json. python3 facts.py <clone of riskmandate.ai>.  Apache 2.0.
Public: every .html under site/, apart from the console, site/admin/."""
import json, pathlib, re, subprocess, sys
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
R = pathlib.Path(sys.argv[1]); S = R / "site"; OUT = pathlib.Path(__file__).parent / "facts.json"
class P(HTMLParser):
    def __init__(s): super().__init__(); s.skip = 0; s.t = []; s.links = []; s.main = 0; s.title = ""; s.h1 = ""; s.at = ""; s.desc = s.robots = s.refresh = ""; s.chrome = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in ("script", "style", "svg", "template"): s.skip += 1
        if t in ("header", "footer", "nav") : s.chrome += 1
        if t in ("title", "h1") and not s.skip: s.at = t
        if t == "meta":
            if a.get("name") == "description": s.desc = a.get("content", "")
            if a.get("name") == "robots": s.robots = a.get("content", "")
            if (a.get("http-equiv") or "").lower() == "refresh": s.refresh = a.get("content", "")
        if t == "a" and a.get("href"): s.links.append((a["href"], bool(s.chrome)))
    def handle_endtag(s, t):
        if t in ("script", "style", "svg", "template") and s.skip: s.skip -= 1
        if t in ("header", "footer", "nav") and s.chrome: s.chrome -= 1
        if t == s.at: s.at = ""
    def handle_data(s, d):
        if s.skip: return
        if s.at == "title": s.title += d
        elif s.at == "h1": s.h1 += d + " "
        if not s.chrome and s.at != "title": s.t.append(d)
pages = {str(f.relative_to(S)): f for f in sorted(S.rglob("*.html")) if not str(f.relative_to(S)).startswith("admin/")}
reg = {p["file"]: p for p in json.loads((S / "pages.json").read_text())["pages"]}; sm = (S / "sitemap.xml").read_text()
def norm(base, h):
    u = urlparse(urljoin("https://riskmandate.ai/" + base, h))
    if u.netloc != "riskmandate.ai": return None
    p = u.path.lstrip("/"); return p + "index.html" if p == "" or p.endswith("/") else p
last = {}; day = None
for l in subprocess.run(["git", "-C", str(R), "log", "--format=@%cs", "--name-only", "--", "site"], capture_output=True, text=True).stdout.splitlines():
    if l.startswith("@"): day = l[1:]
    elif l.startswith("site/"): last.setdefault(l[5:], []).append(day)
F, inl = {}, {k: set() for k in pages}
for k, f in pages.items():
    p = P(); p.feed(f.read_text(errors="replace")); w = " ".join(" ".join(p.t).split()); out = set()
    for h, c in p.links:
        n = norm(k, h)
        if n in pages and n != k and not c: out.add(n)
    for n in out: inl[n].add(k)
    g = reg.get(k, {}); d = last.get(k, [])
    F[k] = {"title": " ".join(p.title.split()), "h1": " ".join(p.h1.split()), "desc": p.desc, "words": len(w.split()), "menu": bool(g) and not g.get("unlisted") and not g.get("private"), "registered": bool(g), "private": bool(g.get("private")), "group": g.get("group", ""), "section": g.get("section", ""), "noindex": "noindex" in p.robots, "redirect": norm(k, re.sub(r".*url=", "", p.refresh, flags=re.I).strip("'\"")) if p.refresh else "", "sitemap": ("riskmandate.ai/" + re.sub(r"index\.html$", "", k) + "<") in sm, "first": d[-1] if d else "", "changes": len(d), "text": w[:0]}
for k in F: F[k]["from"] = sorted(inl[k]); F[k].pop("text")
OUT.write_text(json.dumps({"commit": subprocess.run(["git", "-C", str(R), "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip(), "pages": F}, indent=1, ensure_ascii=False)); print(len(F), "pages")
