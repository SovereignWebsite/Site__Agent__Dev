#!/usr/bin/env python3
"""Makes the three home pages, from the parts in this folder. The drawings stay beside them, in src/. Python 3, nothing else.  Apache 2.0."""
import base64, html, json, pathlib
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text()
PIC = "https://newsroom.sgit.ai/demos/riskmandate-starter/riskmandate-starter.png"
HERE = "https://newsroom.sgit.ai/demos/riskmandate-starter/index.html"
SHA = "99ee74256ef3a1624282e583d0f31a2ef557d142c4d46cf0424a72a507ce90a2"
RM = "https://riskmandate.ai/"
CONTACT = json.loads(T("site.json"))["contact"]
WORDS = "Interview me with this picture: what can you do here, and what do I want you to do?"
SAY = f'<div class="say"><q id="words">{WORDS}</q><button type="button" id="copy">Copy the sentence</button></div>'
AGENTS = [("Claude’s Gmail connector", "Can it send mail without asking you first?", "claude-gmail-connector"),
  ("ChatGPT in the browser", "What can it reach when nothing is connected?", "chatgpt-web"),
  ("Claude in the browser, with connectors", "Which of your accounts can it use?", "claude-web-connectors"),
  ("Microsoft 365 connector", "Does it see shared mailboxes too?", "claude-m365-connector"),
  ("Claude Code on your machine", "Which files on your computer can it read?", "claude-code-cli"),
  ("Claude Code on the web", "What can it change outside of your project?", "claude-code-web")]
WHY = {
 "a": ("Take it", "Do you know what your agent can do?", "Only the picture, and the four steps beside it. It is for somebody who came from a link and is ready to try."),
 "b": ("Talk to it", "What can your agent do? Ask it.", "You have a short talk with a made-up agent before you take anything. It is for somebody who does not yet see why they would put a picture in a chat."),
 "d": ("Take it, and talk", "Do you know what your agent can do?", "Design A, with a short talk in place of the still picture. Somebody can try it on the page at once, and the four steps for their own agent are beside it."),
 "c": ("The keys", "Who gave your agent all those keys?", "It gives something at once: for each key that an agent can have, what could happen and what stops it. It is for somebody who has not thought about it yet."),
}
USE = {"d": "abd"}; JS = {"d": "b"}
data = lambda n, m: f"data:{m};base64," + base64.b64encode((H / n).read_bytes()).decode()
sets = [{"id": s["id"], "name": s["name"], "rows": [{k: r[k] for k in ("id", "can", "could_happen", "to_stop_it")} for r in s["rows"]]} for s in json.loads(T("tool-sets.json"))["sets"]]
cards = "".join(f'<li><a class="pic" href="{RM}abp-vault-{s}.html"><i>Agent Behaviour Policy</i><b>{n}</b><span>{q}</span><small>From September 2026. Being checked again.</small></a></li>' for n, q, s in AGENTS)
COPY = """document.getElementById("copy").onclick=async e=>{const b=e.currentTarget,q=document.getElementById("words");try{await navigator.clipboard.writeText(q.textContent);b.textContent="Copied"}catch{getSelection().selectAllChildren(q);b.textContent="Selected: copy it now"}setTimeout(()=>{b.textContent="Copy the sentence"},4000)}"""
def page(k):
    name, title, why = WHY[k]; body = T(k + ".body.html")
    for n in ("front.webp", "art.webp", "art-1.webp"): body = body.replace("{{" + n + "}}", "src/" + n)
    for a, b in (("PIC", PIC), ("HERE", HERE), ("SAY", SAY), ("WORDS", WORDS)): body = body.replace("{{" + a + "}}", b)
    js = (f"const SETS={json.dumps(sets, ensure_ascii=False)}\n" + T(JS.get(k, k) + ".js") if (H / (JS.get(k, k) + ".js")).exists() else "") + COPY
    mark = data("riskmandate-mark.svg", "image/svg+xml")
    return f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} RiskMandate, design {k.upper()}</title>
<meta name="description" content="A design for the home page of riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}">
<style>
{T("base.css")}{"".join(T(c + ".css") for c in USE.get(k, k))}</style></head><body>
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}abp.html">How it works</a><a href="{RM}agent-behaviour-policy.html">Behaviour policies</a><a href="{CONTACT}">Contact</a></nav></div></header>
<main>
{body}<section class="agents"><div class="w"><h2>Or start from the agent that you use</h2><p>Each one has its own Agent Behaviour Policy (ABP): what it can do, what it was asked to do, and what is in the way. We are checking them again, one by one.</p><ul>{cards}</ul><p><a href="{RM}agent-behaviour-policy.html">See all sixteen</a></p></div></section>
<section class="not"><div class="w"><h2>What the picture does not do</h2><ul><li>It stops nothing by itself. What stops a tool is to switch it off, or a limit that your agent can’t change.</li><li>What your agent says about its reach is its own view. “Not known” is a good answer.</li><li>Nobody else checks what the two of you write down.</li><li>We tried it with Claude, in our own test set-up. We have not tried it in every app. <a href="{CONTACT}">Tell us what it said that you did not expect.</a></li></ul></div></section>
<aside class="why" aria-label="About this design"><div class="w"><p><strong>Design {k.upper()} of four, “{name}”. It is not live.</strong> {why}</p></div></aside>
</main>
<footer class="foot"><div class="w"><p>The starter picture is a beta. Its SHA-256, to see if your copy is this one:<br><code>{SHA}</code></p><p>Words and pictures: CC BY 4.0. Code: Apache 2.0. The name and the logo of RiskMandate are not part of these licences.</p></div></footer>
<script>{{
{js}
}}</script></body></html>
"""
for k in sorted(WHY):
    f = H.parent / f"home-{k}.html"; f.write_text(page(k)); print(f.name, f.stat().st_size)
items="".join(f'<li><a href="home-{k}.html"><img src="home-{k}-390.webp" width="390" height="664" alt="The first screen of design {k.upper()} on a phone"></a><h2><a href="home-{k}.html">{k.upper()}. {n}</a></h2><p>{w}</p></li>' for k,(n,_,w) in sorted(WHY.items()))
(H.parent/"designs.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Four home pages for riskmandate.ai</title><meta name="robots" content="noindex"><link rel="icon" href="{data("riskmandate-mark.svg","image/svg+xml")}"><style>
{T("base.css")}main{{padding-block:44px 64px}}.three{{list-style:none;padding:0;margin-top:32px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px}}.three img{{border-radius:12px;box-shadow:0 0 0 1px var(--border);width:100%;height:auto}}.three h2{{margin:18px 0 6px;font-size:24px}}.three a{{color:var(--text)}}.w>p{{margin-top:12px;max-width:70ch}}@media(max-width:800px){{.three{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body><main class="w"><h1>Four home pages for riskmandate.ai</h1><p>Task rm-28. These are designs, and none of them is live. All four have the same picture, the same button and the same agents below. What a person sees first is different.</p><ul class="three">{items}</ul></main></body></html>
""")
