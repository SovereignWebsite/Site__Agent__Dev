#!/usr/bin/env python3
"""Makes the drawings of rm-103. python3 build.py <riskmandate-starter.png>.  Apache 2.0.
The words of the key are read from the starter picture. Another picture stops the build until its SHA-256 is written here."""
import base64, hashlib, html, json, pathlib, sys, zipfile
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text()
SHA = "8fa792e0cf0308900a1ebcda51f5b2d7555df5d902ec75d71886ca574248423a"
b = pathlib.Path(sys.argv[1]).read_bytes(); got = hashlib.sha256(b).hexdigest()
if got != SHA: sys.exit("another picture: " + got)
sets = json.loads(zipfile.ZipFile(sys.argv[1]).read("templates/tool-sets.json"))["sets"]
r = next(r for s in sets for r in s["rows"] if r["id"] == "mail.send")
KEY = {"id": r["id"], "can": r["can"], "risk": r["could_happen"], "stop": r["to_stop_it"], "undo": r["undo"]}
HAS = "mail.send mail.read mail.draft mail.delete calendar.read calendar.write files.read files.share web.reach memory.read".split()
ROWS = [{k: r[k] for k in ("id", "can", "abp", "could_happen", "to_stop_it")} for i in HAS for s in sets for r in s["rows"] if r["id"] == i]
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode()
js = lambda n, v: f"const {n}=" + json.dumps(v, ensure_ascii=False).replace("</", "<\\/") + "\n"
P = {
 "a": ("a-thread", "Follow one key", "Your agent can send mail in your name. This is what happens to that one line, from your app to your next chat.", "A, a thread", "You scroll, and the gold line goes with you. When you change your answer or the switch, all that comes after it changes."),
 "b": ("b-layers", "What is under the switch?", "One line, and eight layers. The gold line stays where it is. You lift off what is around it.", "B, layers", "One screen, no scroll. Each press lifts one layer, and the line does not move. The button always asks the next question."),
 "d": ("d-builder", "Build your picture", "A made-up mail helper has ten keys. Say what you want for each one. The picture draws itself, and so do the files that go inside.", "D, a sketch of the builder (rm-32)", "Drag a key to an answer, or press the answer. The key that you moved last is gold: on the picture and in the file too. It does not save yet."),
 "c": ("c-before-after", "One question, three endings", "You ask your agent for the same thing. What it does depends on what you said, and on one switch.", "C, before and after", "The end comes first: what a person sees in a chat. Then the way back, from the answer to the switch."),
}
for k, (name, title, lead, form, why) in P.items():
    if not (H / (k + ".js")).exists(): continue
    f = H.parent / (name + ".html"); f.write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta http-equiv="content-security-policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; form-action 'none'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}. RiskMandate, a drawing</title><meta name="description" content="A drawing for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T(k + ".css")}.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}</style></head><body>
<header class="top"><div class="w"><span class="brand"><img src="{mark}" alt="" width="26" height="26">RiskMandate</span></div></header>
<main class="w"><div class="hero"><h1>{title}</h1><p class="lead">{lead}</p></div><div id="app"></div><noscript><p>This drawing needs JavaScript.</p></noscript></main>
<footer class="note"><div class="w"><p><b>Drawing {form}. Not live.</b> {why}</p><p>The mail helper, the mail and the chat are made up, and your app looks different. A real agent can answer in another way. The words of the key are from the starter picture, 8fa792e0. Nothing that you press is sent or kept. Code Apache 2.0, the rest CC BY 4.0.</p></div></footer>
<script>{{
{js("KEY", KEY)}{js("ROWS", ROWS) if k == "d" else ""}{T("core.js")}{T(k + ".js")}}}</script></body></html>
"""); print(f.name, f.stat().st_size)

items = "".join(f'<li><a href="{n}.html"><img src="{n}-390.webp" width="585" height="996" alt="A phone with drawing {f.split(",")[0]}"></a><h2><a href="{n}.html">{f}</a></h2><p>{w}</p></li>' for n, _, _, f, w in sorted(P.values()))
(H.parent / "drawings.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>One key, in three forms. RiskMandate, drawings</title><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}main{{padding-block:36px 64px}}.w{{max-width:1240px}}.four{{margin-top:28px;display:grid;gap:36px 28px;grid-template-columns:repeat(4,minmax(0,1fr))}}.four img{{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--border)}}.four h2{{font-size:22px;margin:16px 0 6px}}.four a{{color:var(--text)}}@media(max-width:900px){{.four{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}@media(max-width:560px){{.four{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body><main class="w"><h1>One key, in three forms</h1><p class="lead">The same key goes through the same eight steps in A, B and C. Which one makes you see that it is about you? D is a sketch of the builder. None of them is live.</p><ul class="four">{items}</ul></main></body></html>
"""); print("drawings.html")
