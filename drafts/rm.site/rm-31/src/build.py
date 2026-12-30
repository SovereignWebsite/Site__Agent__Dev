#!/usr/bin/env python3
"""Makes interview.html from the starter picture. python3 build.py <riskmandate-starter.png>.  Apache 2.0.
The questions are read from templates/tool-sets.json inside the picture. Another picture stops the build until its SHA-256 is written here."""
import base64, hashlib, json, pathlib, sys, zipfile
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text(); RM = "https://riskmandate.ai/"
SITE = H.parents[2] / "rm-28/work/src/site.json"  # one setting, for all pages
CONTACT = json.loads(SITE.read_text())["contact"]
SHA = "8fa792e0cf0308900a1ebcda51f5b2d7555df5d902ec75d71886ca574248423a"
b = pathlib.Path(sys.argv[1]).read_bytes(); got = hashlib.sha256(b).hexdigest()
if got != SHA: sys.exit("another picture: " + got)
d = json.loads(zipfile.ZipFile(sys.argv[1]).read("templates/tool-sets.json"))
D = {"contact": CONTACT, "version": d["format"].split(", ")[-1] + ", SHA-256 " + SHA[:12], "sets": [{"id": s["id"], "name": s["name"], "rows": [{k: r[k] for k in ("id", "can", "could_happen", "undo", "to_stop_it")} for r in s["rows"]]} for s in d["sets"]], "uses": d["uses"], "question": d["question"]}
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode()
js = "const DATA=" + json.dumps(D, ensure_ascii=False).replace("</", "<\\/") + "\n" + T("page.js")
(H.parent / "interview.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta http-equiv="content-security-policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data:; form-action 'none'; base-uri 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>What can your agent do? The interview. RiskMandate, a design</title><meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}</style></head><body>
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}abp.html">How it works</a><a href="{RM}agent-behaviour-policy.html">Behaviour policies</a><a href="{CONTACT}">Contact</a></nav></div></header>
<main class="w iv"><div id="app"></div><noscript><p>This page needs JavaScript. You can <a href="https://newsroom.sgit.ai/demos/riskmandate-starter/riskmandate-starter.png">take the starter picture</a> and give it to your agent instead.</p></noscript></main>
<footer class="foot"><div class="w"><p>A design for riskmandate.ai. It is not live. The questions are from the starter picture, {d["format"].split(", ")[-1]}, SHA-256:<br><code>{SHA}</code></p><p>Words: CC BY 4.0. Code: Apache 2.0. The name and the logo of RiskMandate are not part of these licences.</p></div></footer>
<script>{{
{js}}}</script></body></html>
"""); print("interview.html", (H.parent / "interview.html").stat().st_size, sum(len(s["rows"]) for s in D["sets"]), "rows")
