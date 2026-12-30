#!/usr/bin/env python3
"""Joins facts.json and proposals.txt into pages.json and ../pages.html. python3 build.py <clone of riskmandate.ai>. It stops when a page has no
proposal, when a line fits no page, or when a page would go to an address that is not there or that moves too.  Apache 2.0."""
import base64, fnmatch, html, json, pathlib, re, sys
sys.argv.append(""); H = pathlib.Path(__file__).parent; SITE = pathlib.Path(sys.argv[1]) / "site"; E = html.escape; T = lambda n: (H / n).read_text()
D = json.loads(T("facts.json")); F = D["pages"]; rules = [[c.strip() for c in l.split("|", 3)] for l in T("proposals.txt").splitlines() if l and l[0] != "#"]
def text(k):
    t = (SITE / k).read_text(errors="replace"); t = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S); return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", t)).split())
# Out of date, proved by the words of the page. Prices: pricing.html says that the pack and the vault were retired on 17 November 2026.
OLD = [(r"[^.]{0,60}(?:the pack as a download|from a downloaded pack|from a pack to)[^.]{0,60}", "Offers the pack, which was retired on 17 November 2026"),
       (r"[^.]{0,50}£25,000 for an MVP[^.]{0,30}", "Another price than the £20,000 of the prices page"),
       (r"This site is JavaScript-rendered inside an isolated frame[^.]{0,50}", "Not true of the site today, which is plain HTML"),
       (r"[^.]{0,40}We are exhibiting (?:on a|, on a)[^.]{0,50}", "Speaks of an event of September 2026 as if it were to come"),
       (r"[^.]{0,60}send, reply and forward do, on by default[^.]{0,40}", "Claude in Auto may send without asking (our reading of 29 December 2026)")]
SKIP = ("archive/", "home-next", "home-diff", "paid-t", "web-summit-2026/", "assets/")
out, used, bad = {}, set(), []
for k, f in F.items():
    hit = [(i, r) for i, r in enumerate(rules) if fnmatch.fnmatchcase(k, r[0])]
    if not hit: bad.append("no proposal: " + k); continue
    i, r = min(hit, key=lambda x: (x[1][0] != k, -len(x[1][0]), x[0])); used.add(i); to = r[2].replace("{rest}", k[6:-5]); why = r[3]
    if "{worry}" in why:
        w = re.sub(r"^Rule RM-R\d+: ", "", f["desc"]); why = "A rule for one worry: " + w.split(". ")[0].rstrip(".")[:150] + "."
    note = [] if k.startswith(SKIP) else [[n, re.sub(r"^\w*[^\w£]+(?=\w)", "", m.group(0)) if m.start() and m.group(0)[0].isalnum() else m.group(0).strip()] for rx, n in OLD for m in [re.search(rx, text(k))] if m]
    out[k] = {"proposal": r[1], "to": to, "why": why, "out_of_date": note, **{x: f[x] for x in ("title", "words", "menu", "private", "first")}, "linked_from": f["from"]}
for k, v in out.items():
    if v["proposal"] in ("join", "redirect"):
        if v["to"] != "admin/index.html" and v["to"] not in out: bad.append(f"{k} goes to {v['to']}, which is not there")
        elif v["to"] in out and out[v["to"]]["proposal"] in ("join", "redirect", "part"): bad.append(f"{k} goes to {v['to']}, which moves too")
        if v["proposal"] == "redirect" and F[k]["redirect"] != v["to"]: bad.append(f"{k} leads to {F[k]['redirect']} today")
    elif F[k]["redirect"]: bad.append(k + " is a redirect")
bad += ["fits no page: " + r[0] for i, r in enumerate(rules) if i not in used]
if bad: sys.exit("\n".join(bad))
(H.parent / "pages.json").write_text(json.dumps({"site": "Risk-Mandate/riskmandate.ai, dev, " + D["commit"], "pages": out}, indent=1, ensure_ascii=False) + "\n")
NAMES = [("keep", "Keep"), ("join", "Join"), ("down", "One level down"), ("redirect", "Leads elsewhere already"), ("part", "Part of another page")]; n = {k: sum(v["proposal"] == k for v in out.values()) for k, _ in NAMES}; old = sum(bool(v["out_of_date"]) for v in out.values())
rows = "".join(f'<tr data-p="{v["proposal"]}"{" data-old" if v["out_of_date"] else ""}><td>{E(k) + " (private)" if v["private"] else f"<a href=https://riskmandate.ai/{E(k)}>{E(k)}</a>"}<small>{E(v["title"][:110])}</small></td><td><b>{dict(NAMES)[v["proposal"]]}</b>{"<small>to " + E(v["to"]) + "</small>" if v["to"] else ""}</td><td>{E(v["why"])}{"".join(f"<small class=old><b>Out of date.</b> {E(a)}: <q>{E(b)}</q></small>" for a, b in v["out_of_date"])}</td><td>{v["words"]:,}</td><td>{len(v["linked_from"])}</td></tr>' for k, v in sorted(out.items(), key=lambda x: ([a for a, _ in NAMES].index(x[1]["proposal"]), x[0])))
btn = "".join(f'<button type="button" data-f="{k}" aria-pressed="false">{t} <b>{n[k]}</b></button>' for k, t in NAMES)
(H.parent / "pages.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Every page of riskmandate.ai, and where it goes</title><meta name="robots" content="noindex"><link rel="icon" href="data:image/svg+xml;base64,{base64.b64encode((H / 'riskmandate-mark.svg').read_bytes()).decode()}"><style>
{T("base.css")}main{{padding-block:40px 64px}}main>p{{margin-top:12px;max-width:74ch}}.f{{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}}.f button{{min-height:44px;padding:8px 14px;border:1.5px solid var(--muted);background:var(--card);color:var(--text);border-radius:99px;font:16px/1.2 var(--sans);cursor:pointer}}.f button[aria-pressed=true]{{background:var(--green);border-color:var(--green);color:var(--card)}}
.s{{display:grid;gap:6px;margin-top:16px;max-width:420px;font-weight:650}}.s input{{font:17px/1.3 var(--sans);padding:11px;border:1.5px solid var(--muted);border-radius:10px;background:var(--card);color:var(--text)}}
table{{border-collapse:collapse;width:100%;margin-top:18px;font-size:16px}}caption{{text-align:left;padding-block:8px;font-weight:650}}th,td{{text-align:left;vertical-align:top;padding:12px 14px 12px 0;border-top:1px solid var(--border)}}td a{{overflow-wrap:anywhere}}td:nth-child(1){{width:30%}}td:nth-child(2){{width:17%}}td:nth-child(n+4),th:nth-child(n+4){{text-align:right}}small{{display:block;font-size:14px;color:var(--muted);margin-top:3px;overflow-wrap:anywhere}}.old{{color:var(--text);background:var(--bg2);padding:6px 10px;border-radius:6px;margin-top:8px}}
@media(max-width:800px){{thead{{display:none}}tr{{display:block;border-top:1px solid var(--border);padding-block:14px}}tr[hidden]{{display:none}}td{{display:block;border:0;padding:3px 0;width:auto!important;text-align:left!important}}td:nth-child(4)::before{{content:"Words: "}}td:nth-child(5)::before{{content:"Linked from: "}}}}
</style></head><body><main class="w"><h1>Every page of riskmandate.ai, and where it goes</h1><p>Task rm-27. {len(out)} public pages, at commit {D["commit"]}. These are proposals, and nothing has changed. Nothing is deleted, and every address keeps working.</p><p><b>One level down</b> means that the page stays at its address, and leaves the front and the small menu. <b>Join</b> means that its content goes into another page, and its address leads there. <b>{old} pages</b> say something that is out of date, with the words beside it.</p>
<div class="f" role="group" aria-label="Show">{btn}<button type="button" data-f="old" aria-pressed="false">Out of date <b>{old}</b></button></div><label class="s">Find a page<input id="q" type="search" autocomplete="off"></label>
<table><caption id="c" aria-live="polite">{len(out)} pages</caption><thead><tr><th scope="col">Page</th><th scope="col">Proposal</th><th scope="col">Reason</th><th scope="col">Words</th><th scope="col">Linked from</th></tr></thead><tbody>{rows}</tbody></table>
<p>“Linked from” counts the public pages that lead to it in their text, without the menu and the foot. Code Apache 2.0, the rest CC BY 4.0.</p></main>
<script>{{const R=[...document.querySelectorAll("tbody tr")].map(r=>[r,r.textContent.toLowerCase()]),B=[...document.querySelectorAll(".f button")],q=document.getElementById("q");let f="";const go=()=>{{let n=0;for(const[r,t]of R){{const y=(!f||(f==="old"?"old"in r.dataset:r.dataset.p===f))&&t.includes(q.value.trim().toLowerCase());r.hidden=!y;n+=y}}document.getElementById("c").textContent=n+(n===1?" page":" pages")}};for(const b of B)b.onclick=()=>{{f=f===b.dataset.f?"":b.dataset.f;for(const x of B)x.setAttribute("aria-pressed",x.dataset.f===f);go()}};q.oninput=go}}</script></body></html>
"""); print(len(out), n, "out of date:", old)
