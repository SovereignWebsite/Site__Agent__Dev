#!/usr/bin/env python3
"""One page for each file in data/, with the same code. Stops if a fact has no source, or a word is not one of ours.
python3 build.py makes the pages and the fronts as HTML; node front.cjs makes the pictures; build.py again puts them in.  Apache 2.0."""
import base64, html, json, pathlib, re, sys
H = pathlib.Path(__file__).parent; O = H.parent; E = html.escape; RM = "https://riskmandate.ai/"
SITE = H.parents[2] / "rm-28/work/src/site.json"  # one setting, for all pages
CONTACT = json.loads(SITE.read_text())["contact"]
T = lambda n: (H / n).read_text(); D = lambda p, m: f"data:{m};base64," + base64.b64encode(p.read_bytes()).decode()
ASK = {"asked": "In our draft, you asked for this.", "never": "In our draft, you never asked for this.", "not said": "Our draft does not say if you want this."}
def check(d):
    ids = {s["id"] for s in d["sources"]}; bad = []
    for x in [d["because"], *d["switch"], *d["rows"], *d["missing"], *d["not_known"]]:
        if not x.get("src") or not set(x["src"]) <= ids: bad.append("no source: " + str(x)[:70])
    for s in d["sources"]:
        if not re.match(r"20\d\d-\d\d-\d\dT\d\d:\d\dZ$", s.get("read", "")): bad.append("no day and minute: " + s["id"])
        if s["maker"] != "RiskMandate" and not s.get("words"): bad.append("no exact words: " + s["id"])
    for r in d["rows"]:
        if r["asked"] not in ASK: bad.append("asked: " + r["id"])
    for r in d["rows"]:
        if r["answer"].startswith("Not known"): bad.append("a row means that it can: " + r["id"])
    t = json.dumps({k: v for k, v in d.items() if k != "sources"}, ensure_ascii=False)
    for w in (r"\bsafe\b", r"\bsecure\b", r"\bcompliant\b", r"(?<!behaviour )\bpolicy\b", "—", r"\bscore\b"):
        if re.search(w, t, re.I): bad.append("word: " + w)
    if bad: sys.exit(d["slug"] + ":\n  " + "\n  ".join(bad))
def day(s): y, m, d = s[:10].split("-"); return f"{int(d)} {['','January','February','March','April','May','June','July','August','September','October','November','December'][int(m)]} {y}"
def cite(x): return "".join(f'<sup><a href="#s-{i}" aria-label="Source {i}">{i}</a></sup>' for i in x["src"])
def front(d):
    li = "".join(f'<li><span>{E(r["short"])}</span><b>{E(r["answer"].split(",")[0])}</b></li>' for r in d["rows"][:5]) + "".join(f'<li><span>{E(r["short"])}</span><b>Not known</b></li>' for r in d["not_known"])
    more = f'<li><span>and {len(d["rows"]) - 5} more, on the page</span></li>' if len(d["rows"]) > 5 else ""
    return f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><style>{T("front.css")}</style><header><span>Agent Behaviour Policy</span><span>Checked {day(d["checked"])}</span></header><main><h1>{E(d["name"])}</h1><p class="big">{E(d["sentence"])}</p><p class="be">{E(d["because"]["t"])}</p><p class="to"><b>To change that:</b> {E(d["switch"][0]["do"])}</p><h2>What it can do</h2><ul>{li}{more}</ul></main><footer><b>A stand-in, to show the page. The real picture is not made yet.</b><span>It is a description, and it stops nothing by itself. riskmandate.ai</span></footer></html>'
def page(d):
    s = d["slug"]; w = O / f"{s}.webp"; mark = D(H / "riskmandate-mark.svg", "image/svg+xml")
    img = w.name if w.exists() else ""
    from_size = re.search(rb"IHDR(.{8})", (O / f"{s}.png").read_bytes(), re.S).group(1) if (O / f"{s}.png").exists() else bytes(8)
    W, Hh = int.from_bytes(from_size[:4], "big"), int.from_bytes(from_size[4:], "big")
    sw = "".join(f'<li><strong>{E(x["do"])}</strong><p>{E(x["where"])}{cite(x)}</p><p>{E(x["note"])}</p></li>' for x in d["switch"])
    rows = "".join(f'<li><div><h3>{E(r["can"])}</h3><p>{E(r["answer"])}</p></div><p><b>What is in the way:</b> {E(r["way"])}{cite(r)}</p><div><small>{ASK[r["asked"]]}</small><small>How we know: {E(r["how"])}.</small></div></li>' for r in d["rows"])
    opts = "".join(f"<option>{E(r['can'])}</option>" for r in d["rows"])
    src = "".join(f'<li id="s-{x["id"]}"><b>{x["id"]}</b><div>{E(x["maker"])}, <a href="{E(x["url"])}">{E(x["title"])}</a>{"<q>" + E(x["words"]) + "</q>" if x.get("words") else ""} <small>Read {day(x["read"])}, {x["read"][11:16]} UTC</small></div></li>' for x in d["sources"])
    log = "".join(f'<li><small>{E(a)}{" UTC" if ":" in a else ""}, {E(b)}</small>{E(c)}</li>' for a, b, c in d["log"])
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(d["name"])}: what it can do. RiskMandate, a design</title>
<meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}</style></head><body data-policy="{E(d["name"])}, {E(d["version"])}">
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}agent-behaviour-policy.html">Behaviour policies</a><a href="{RM}abp.html">How it works</a><a href="{CONTACT}">Contact</a></nav></div></header>
<main><div class="w p"><div class="pica"><img src="{img}" width="{W}" height="{Hh}" alt="The front of the picture. Everything on it is also in the text of this page."></div>
<div class="t"><h1>{E(d["name"])}</h1><p class="big">{E(d["sentence"])}</p><p class="be">{E(d["because"]["t"])}{cite(d["because"])}</p><p class="you">{E(d["you"])}</p>
<div class="press"><a class="go" href="{s}.png" download data-event="policy.taken" data-value="{s}">Take the picture</a><a class="b2" href="#open">Open it here</a><p>Checked on {day(d["checked"])} by {E(d["checked_by"])}.</p></div>
<p class="stand"><b>A stand-in.</b> {E(d["stand_in"])}</p></div></div>
<section class="sec white"><div class="w"><h2>What to switch, and where</h2><ul class="sw">{sw}</ul></div></section>
<section class="sec" id="open"><div class="w"><h2>What it can do</h2><p class="stand">This is the Agent Behaviour Policy (ABP): what it can do, what you asked for, and what is in the way. It describes, and it stops nothing by itself. What the person on this page asked for is our draft. Your answer can be different.</p><ul class="rows">{rows}</ul></div></section>
<section class="sec white"><div class="w two"><div><h2>What we do not know</h2><ul>{"".join(f'<li>{E(x["can"])}. {E(x["way"])}{cite(x)}</li>' for x in d["not_known"])}{"".join(f"<li>{E(x)}</li>" for x in d["unknown"])}</ul></div><div><h2>What is not in the list yet</h2><ul>{"".join(f'<li>{E(x["t"])}{cite(x)}</li>' for x in d["missing"])}</ul></div></div></section>
<section class="sec" id="correct"><div class="w"><h2>Is something wrong?</h2><p class="be">Or did it say something that you did not expect? Write it here, copy it, and paste it on our contact page. This page sends nothing. Please leave out names and passwords.</p>
<div class="fix"><label for="row">What is it about?<select id="row"><option>All of it</option>{opts}</select></label><label for="say">What is wrong, or what did you not expect?<textarea id="say" rows="4"></textarea></label><button class="go" type="button" id="copy">Copy my correction</button><output id="st" aria-live="polite"></output><a href="{CONTACT}">Go to the contact page</a><pre id="out" hidden></pre></div></div></section>
<section class="sec white"><div class="w two"><div><h2>Where it comes from</h2><ul class="src">{src}</ul></div><div><h2>Who did what, and when</h2><ol class="log">{log}</ol><p class="stand">The page of today is <a href="{E(d["old"]["page"])}">the one of {day(d["old"]["as_at"])}</a>. {E(d["old"]["why"])}</p></div></div></section></main>
<footer class="foot"><div class="w"><p>A design for riskmandate.ai. It is not live. Version: {E(d["version"])}.</p><p>Words and pictures: CC BY 4.0. Code: Apache 2.0. The name and the logo of RiskMandate are not part of these licences.</p></div></footer>
<script>{{
{T("page.js")}}}</script></body></html>
"""
for f in sorted((H / "data").glob("*.json")):
    d = json.loads(f.read_text()); check(d); (O / f"{d['slug']}.html").write_text(page(d))
    if len(sys.argv) > 1: (pathlib.Path(sys.argv[1]) / f"{d['slug']}.front.html").write_text(front(d))
    print(d["slug"], (O / f"{d['slug']}.html").stat().st_size)
