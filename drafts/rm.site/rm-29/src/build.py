#!/usr/bin/env python3
"""One page for each file in data/, with the same code. Stops if a fact has no source, or a word is not one of ours.
python3 build.py makes the pages and the fronts as HTML; node front.cjs makes the pictures; build.py again puts them in.  Apache 2.0."""
import base64, html, json, pathlib, re, sys
H = pathlib.Path(__file__).parent; O = H.parent; E = html.escape; RM = "https://riskmandate.ai/"
SITE = H.parents[2] / "rm-28/work/src/site.json"  # one setting, for all pages
CONTACT = json.loads(SITE.read_text())["contact"]
T = lambda n: (H / n).read_text(); D = lambda p, m: f"data:{m};base64," + base64.b64encode(p.read_bytes()).decode()
ASK = {"asked": "In our draft, you asked for this.", "never": "In our draft, you never asked for this.", "not said": "Our draft does not say if you want this."}
HOW = {"measured": "Seen on the thing itself", "observed": "Seen on the thing itself", "documented": "The makers’ pages", "derived": "We worked it out. No page says it", "inferred": "We think so, from how it is made", "self-reported": "The agent says so"}
WORDS = json.loads((H.parents[2] / "rm-30/work/words-1.json").read_text())["front"]["asks"]  # the same words as on the picture
HOLD = {"none": "Nothing.", "expectation": "A rule in words. Nothing holds it.", "not-known": "Not known."}  # else the row says it, in `by`
SELF = "authenticate-as.credential.tenant"  # acting as you: no answer to "am I asked?", and last
AS_YOU = lambda say: "It does all of this as you." if say == "Do all of this as you" else say.rstrip(".") + "."
ORDER = lambda r: (r["capability"] == SELF, {"nobody": 0, "a-program": 1, "until-you-say": 2, "not-known": 3, "each-time": 4}[r["asks"]])
def join(d):
    """With "abp", every fact comes from the data of the picture (picture.abp/1, issues/rm-30/work/kind-9.md), and this file has only what the picture has not."""
    if "abp" not in d: return d
    a = json.loads((H.parents[2] / d["abp"]).read_text())
    if a["schema"] != "picture.abp/1" or a["words"] != 1: sys.exit(d["slug"] + ": another form of data")
    back = {(r.get("allowed_by"), r.get("take_back")) for r in a["rows"]}; one = len(back) == 1 and None not in next(iter(back))
    gone = [k for k, v in (("row_src", {r["capability"] for r in a["rows"]}), ("not_known_say", set(a.get("not_known", [])))) if set(d[k]) != v] + (["open_src"] if len(d["open_src"]) != len(a.get("open", [])) else [])
    if gone: sys.exit(d["slug"] + ": the data of the picture has changed, look at " + ", ".join(gone))
    d.update(name=a["title"], **{"is": a["shape"]}, version=f"{a['version']}, {day(a['as_at'])}", checked=a.get("checked", a["as_at"]), sentence=a["headline"], because={"t": a.get("sentence", ""), "src": d["sentence_src"]},
        switch=[{"do": a["switch"]["what"], "where": a["switch"]["where"], "note": d["switch_note"], "src": d["switch_src"]}] + ([{"do": "Or take it all back.", "where": next(iter(back))[1] + ".", "note": "Then it can do none of this. " + next(iter(back))[0] + " is what allows it.", "src": d["take_back_src"]}] if one else []),
        rows=[{"id": r["capability"], "can": r["say"], "short": r["say"], "answer": "Yes", "ask": "" if r["capability"] == SELF else WORDS[r["asks"]] + ".", "as_you": AS_YOU(r["say"]) if r["capability"] == SELF else "", "limit": r.get("limit_wanted", ""), "way": HOLD.get(r["barrier"]) or r["by"].rstrip(".") + ".", "take": "" if one or "take_back" not in r else f"You can take this back: {r['take_back']}.", "asked": {"asked for": "asked", "not wanted": "never", "not said": "not said"}[r["asked"]], "how": HOW[r["evidence"]], "src": d["row_src"][r["capability"]] + (d["way_src"] if r["barrier"] == "setting" else [])} for r in sorted(a["rows"], key=ORDER)],
        not_known=[{"can": q, "way": "", "src": src} for q, src in zip(a.get("open", []), d["open_src"])] + [{"can": d["not_known_say"][c][0], "way": "", "src": d["not_known_say"][c][1]} for c in a.get("not_known", [])], unknown=[], cannot=a.get("cannot", []), looked=23 - len(a.get("not_known", [])))
    return d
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
    li = "".join(f'<li><span>{E(r["short"])}<small>{E(r["ask"])}</small></span></li>' if r.get("ask") else f'<li><span>{E(r["short"])}</span><b>{E(r["answer"].split(",")[0])}</b></li>' for r in d["rows"][:5]) + "".join(f'<li><span>{E(r["short"])}</span><b>Not known</b></li>' for r in d["not_known"] if "short" in r)
    more = f'<li><span>and {len(d["rows"]) - 5} more, on the page</span></li>' if len(d["rows"]) > 5 else ""
    return f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><style>{T("front.css")}</style><header><span>Agent Behaviour Policy</span><span>Checked {day(d["checked"])}</span></header><main><h1>{E(d["name"])}</h1><p class="big">{E(d["sentence"])}</p><p class="be">{E(d["because"]["t"])}</p><p class="to"><b>To change that:</b> {E(d["switch"][0]["do"])}</p><h2>What it can do</h2><ul>{li}{more}</ul></main><footer><b>A stand-in, to show the page. The real picture is not made yet.</b><span>It is a description, and it stops nothing by itself. riskmandate.ai</span></footer></html>'
def page(d):
    s = d["slug"]; w = O / f"{s}.webp"; mark = D(H / "riskmandate-mark.svg", "image/svg+xml")
    img = w.name if w.exists() else ""
    from_size = re.search(rb"IHDR(.{8})", (O / f"{s}.png").read_bytes(), re.S).group(1) if (O / f"{s}.png").exists() else bytes(8)
    W, Hh = int.from_bytes(from_size[:4], "big"), int.from_bytes(from_size[4:], "big")
    sw = "".join(f'<li><strong>{E(x["do"])}</strong><p>{E(x["where"])}{cite(x)}</p><p>{E(x["note"])}</p></li>' for x in d["switch"])
    def row(r):
        if r.get("as_you"): return f'<li class="as"><h3>{E(r["as_you"])}{cite(r)}</h3>{"<p>" + E(r["take"]) + "</p>" if r["take"] else ""}</li>'
        said = f'<div><small>{ASK[r["asked"]]}</small><small>How we know: {E(r["how"])}.</small></div></li>'
        if "ask" not in r: return f'<li><div><h3>{E(r["can"])}</h3><p>{E(r["answer"])}</p></div><p><b>What is in the way:</b> {E(r["way"])}{cite(r)}</p>{said}'
        limit = f'<p><b>You wanted:</b> {E(r["limit"].rstrip("."))}. Nothing holds it to that.</p>' if r["limit"] else ""
        return f'<li><h3>{E(r["can"])}</h3><div><p class="ask">{E(r["ask"])}</p><p>What is in the way: {E(r["way"])}{cite(r)}</p>{limit}{"<p>" + E(r["take"]) + "</p>" if r["take"] else ""}</div>{said}'
    rows = "".join(row(r) for r in d["rows"])
    opts = "".join(f"<option>{E(r['can'])}</option>" for r in d["rows"])
    src = "".join(f'<li id="s-{x["id"]}"><b>{x["id"]}</b><div>{E(x["maker"])}, <a href="{E(x["url"])}">{E(x["title"])}</a>{"<q>" + E(x["words"]) + "</q>" if x.get("words") else ""} <small>Read {day(x["read"])}, {x["read"][11:16]} UTC</small></div></li>' for x in d["sources"])
    log = "".join(f'<li><small>{E(a)}{" UTC" if ":" in a else ""}, {E(b)}</small>{E(c)}</li>' for a, b, c in d["log"])
    old = f'The page of today is <a href="{E(d["old"]["page"])}">the one of {day(d["old"]["as_at"])}</a>. {E(d["old"]["why"])}' if "old" in d else "There is no page for it on riskmandate.ai today."
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(d["name"])}: what it can do. RiskMandate, a design</title>
<meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}</style></head><body data-policy="{E(d["name"])}, {E(d["version"])}">
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}agent-behaviour-policy.html">Behaviour policies</a><a href="{RM}abp.html">How it works</a><a href="{CONTACT}">Contact</a></nav></div></header>
<main><div class="w p"><div class="pica"><img src="{img}" width="{W}" height="{Hh}" alt="The front of the picture. Everything on it is also in the text of this page."></div>
<div class="t"><h1>{E(d["name"])}</h1><p class="big">{E(d["sentence"])}</p><p class="be">{E(d["because"]["t"])}{cite(d["because"])}</p><p class="you">{E(d["you"])}</p>
<div class="press"><a class="go" href="{s}.png" download data-event="policy.taken" data-value="{s}">Take the picture</a><a class="b2" href="#open">Open it here</a><p>Checked on {day(d["checked"])} by {E(d["checked_by"])}.</p></div>
<p class="stand">{"" if "abp" in d else "<b>A stand-in.</b> "}{E(d["stand_in"])}</p></div></div>
<section class="sec white"><div class="w"><h2>What to switch, and where</h2><ul class="sw">{sw}</ul></div></section>
<section class="sec" id="open"><div class="w"><h2>What it can do</h2><p class="stand">This is the Agent Behaviour Policy (ABP): what it can do, {"if you are asked first, " if "looked" in d else ""}what you asked for, and what is in the way. It describes, and it stops nothing by itself. What the person on this page asked for is our draft. Your answer can be different.{" We have an answer for " + str(d["looked"]) + " of the 23 things that our list has for any agent." if "looked" in d else ""}</p><ul class="rows">{rows}</ul></div></section>
<section class="sec white"><div class="w two"><div><h2>What we do not know</h2><ul>{"".join(f'<li>{E(x["can"].rstrip("."))}{"" if x["can"][-1] == "?" else "."} {E(x["way"])}{cite(x)}</li>' for x in d["not_known"])}{"".join(f"<li>{E(x)}</li>" for x in d["unknown"])}</ul></div><div><h2>What is not in the list yet</h2><ul>{"".join(f'<li>{E(x["t"])}{cite(x)}</li>' for x in d["missing"])}</ul>{"<h2 class=more>What it cannot do</h2><ul>" + "".join(f"<li>{E(x["say"])}. {E(x["by"])}.</li>" for x in d["cannot"]) + "</ul>" if d.get("cannot") else ""}</div></div></section>
<section class="sec" id="correct"><div class="w"><h2>Is something wrong?</h2><p class="be">Or did it say something that you did not expect? Write it here, copy it, and paste it on our contact page. This page sends nothing. Please leave out names and passwords.</p>
<div class="fix"><label for="row">What is it about?<select id="row"><option>All of it</option>{opts}</select></label><label for="say">What is wrong, or what did you not expect?<textarea id="say" rows="4"></textarea></label><button class="go" type="button" id="copy">Copy my correction</button><output id="st" aria-live="polite"></output><a href="{CONTACT}">Go to the contact page</a><pre id="out" hidden></pre></div></div></section>
<section class="sec white"><div class="w two"><div><h2>Where it comes from</h2><ul class="src">{src}</ul></div><div><h2>Who did what, and when</h2><ol class="log">{log}</ol><p class="stand">{old}</p></div></div></section></main>
<footer class="foot"><div class="w"><p>A design for riskmandate.ai. It is not live. Version: {E(d["version"])}.</p><p>Words and pictures: CC BY 4.0. Code: Apache 2.0. The name and the logo of RiskMandate are not part of these licences.</p></div></footer>
<script>{{
{T("page.js")}}}</script></body></html>
"""
for f in sorted((H / "data").glob("*.json")):
    d = join(json.loads(f.read_text())); check(d); (O / f"{d['slug']}.html").write_text(page(d))
    if len(sys.argv) > 1: (pathlib.Path(sys.argv[1]) / f"{d['slug']}.front.html").write_text(front(d))
    print(d["slug"], (O / f"{d['slug']}.html").stat().st_size)
