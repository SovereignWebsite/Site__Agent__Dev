#!/usr/bin/env python3
"""Makes privacy.html and proof.html from text.txt. Stops when a proof is not, word for word, in what it names.  Apache 2.0.
python3 build.py <sg-obs.js v1.6.4> <README.md of Site__Template__Observability> <privacy.md of riskmandate.ai> <the privacy page of SGit Send, saved> <site/vaults/index.json>"""
import json
import base64, hashlib, html, pathlib, re, sys
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text(); E = html.escape; I = H.parents[2]
norm = lambda s: " ".join(html.unescape(s).replace("’", "'").split())
src = {"D": (I / "rm-34/work/counting-design.md").read_text(), "Q": (I / "rm-33/work/question.html").read_text(), "K": T("decided.txt"), **{k: pathlib.Path(p).read_text() for k, p in zip("COPS", sys.argv[1:5])}}
if hashlib.sha256(src["C"].encode()).hexdigest()[:8] != "0ef49201": sys.exit("another version of the counter")
N = {k: norm(v) for k, v in src.items()}; NAMES = {"D": "the design of rm-34", "C": "the code of the counter, v1.6.4", "O": "the README of the counter", "P": "the page of today", "S": "the page of SGit Send", "Q": "the question of rm-33", "K": "a decision of 30 December 2026, in decided.txt"}
names = [v["slug"] for v in json.loads(pathlib.Path(sys.argv[5]).read_text())["vaults"] if v.get("vid")] + ["own-file", "starter"]  # the fixed list of the design
out, proof, bad, lst = [], [], [], ""; day = '<span class="day">the day of the release</span>'
for l in T("text.txt").splitlines():
    if not l or l[0] == "#": continue
    kind, words, pr = [x.strip() for x in l.split(" | ", 2)] if l.count(" | ") > 1 else [*[x.strip() for x in l.split("|", 2)][:2], ""]
    ps = [(p[0], p[3:].strip()) for p in re.split(r"\s*;;\s*", pr) if p]
    for k, q in ps:
        if norm(q) not in N[k]: bad.append(f"not in {NAMES[k]}: {q}")
    if kind not in ("h1", "h2", "switch") and words != "@NAMES@" and not ps: bad.append("no proof: " + words)
    t = E(words).replace("@DAY@", day); want = {"li": "ul", "ev": "ol"}.get(kind, "")
    if lst != want: out.append((f"</{lst}>" if lst else "") + (f"<{want}>" if want else "")); lst = want
    out.append({"h1": f"<h1>{t}</h1>", "h2": f"<h2>{t}</h2>", "lead": f'<p class="lead">{t}</p>', "p": f"<p>{t}</p>", "li": f"<li>{t}</li>", "ev": f"<li>{t}</li>", "open": f'<p class="open"><b>To decide.</b> {t}</p>', "switch": '<div class="sw"><p>The counter is off. This is a design.</p><button class="b2" type="button" disabled>Pause</button><button class="b2" type="button" disabled>What this page sent</button></div>'}[kind])
    if words == "@NAMES@": out[-1] = "<details><summary>The names that a note can carry</summary><p>" + E(", ".join(names)) + ".</p></details>"; continue
    if ps: proof.append((words, ps, kind))
old = []
for s in T("old.txt").splitlines():
    m = [l for l in src["P"].splitlines() if s in l]
    if len(m) != 1: bad.append("not once in the page of today: " + s); continue
    t = m[0] if s[0] == "|" or s[:7] in ("Nothing", "If you ", "The con") else re.search(re.escape(s), m[0]).group(0)
    t = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t.strip("| ").replace(" | ", ": ")).replace("**", "").replace("`", ""); old.append(f"<blockquote><p>{E(t)}</p></blockquote>")
if bad: sys.exit("\n".join(bad))
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode(); opens = sum(k == "open" for *_, k in proof)
def shell(title, main): return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}</style></head><body><header class="top"><div class="w"><a class="brand" href="https://riskmandate.ai/"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a></div></header>
<main class="w">{main}</main>
<aside class="why" aria-label="About this design"><div class="w"><p><strong>A design. It is not live, and nothing is counted.</strong> {opens} things are still to decide, in the dashed boxes. The parts of the page about email and payments stay as they are. <a href="proof.html">The proof of each sentence</a> · <a href="privacy.html">The page</a></p></div></aside></body></html>
"""
(H.parent / "privacy.html").write_text(shell("Privacy, the new words. RiskMandate, a design", "\n".join(out) + (f"</{lst}>" if lst else "") + f'<section class="old" id="before"><h2>What this page said before {day}</h2><p>From 23 September 2026, this site counted nothing. These are the passages that changed, as they stood on 30 December 2026. <a href="https://github.com/Risk-Mandate/riskmandate.ai/blob/0ca5891/site/privacy.md">The whole page of that day</a> is in the public record.</p>{"".join(old)}</section>'))
(H.parent / "proof.html").write_text(shell("The proof of each sentence. RiskMandate, a design", "<h1>The proof of each sentence</h1><p>The words of the page, and where they come from, word for word. A program looked each one up.</p>" + "".join(f'<h2 style="font-size:18px;margin-top:28px">{"To decide: " if k == "open" else ""}{E(w).replace("@DAY@", "the day of the release")}</h2><ul>' + "".join(f"<li>In {NAMES[a]}: <q>{E(q)}</q></li>" for a, q in ps) + "</ul>" for w, ps, k in proof)))
print(len(proof), "sentences or groups with proof,", opens, "to decide,", len(old), "old passages")
