#!/usr/bin/env python3
"""Makes question.html: the part (question.html.part, question.css, question.js, envelope.js) on a page of its own.  Apache 2.0."""
import base64, hashlib, json, pathlib, sys
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text()
SITE = H.parents[2] / "rm-28/work/src/site.json"  # one setting, for all pages
CONTACT = json.loads(SITE.read_text())["contact"]
if hashlib.sha256((H / "envelope.js").read_bytes()).hexdigest() != "3dc1b02692b259e479d4277732b4de2cea39224d5e1d375064a2bb91ac344ca7": sys.exit("envelope.js is not the one of the contact form")
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode(); RM = "https://riskmandate.ai/"
(H.parent / "question.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>One question at the end. RiskMandate, a design</title><meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("question.css")}main{{padding-block:32px 64px}}</style></head><body>
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}abp.html">How it works</a></nav></div></header>
<main class="w"><h1 style="font-size:18px;letter-spacing:0;color:var(--muted);margin-bottom:10px">At the end of the interview</h1>
{T("question.html.part").replace("@CONTACT@", CONTACT)}</main>
<aside class="why" aria-label="About this design"><div class="w"><p><strong>A design. Nothing is sent.</strong> The words are encrypted in your browser to a key that is thrown away at once. <label><input type="checkbox" id="q-fail"> Show me what happens when it fails</label></p><p id="q-note"></p></div></aside>
<script>{T("envelope.js")}</script><script>{T("question.js")}</script><script>document.addEventListener("rm-question",e=>{{document.getElementById("q-note").textContent=e.detail.sent?"":"In this design nothing left your browser. It would have been "+e.detail.bytes+" characters, encrypted."}})</script></body></html>
""")
