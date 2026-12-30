#!/usr/bin/env python3
"""Makes numbers.html from a file of weeks. python3 build.py [made-up.json].  Apache 2.0. The marks of made-up numbers are drawn unless the file says "made_up": false."""
import base64, json, pathlib, sys
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text(); d = json.loads(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else H / "made-up.json").read_text())
for w in d["weeks"]:
    if w["counted"] is not True and (w.get("steps") is not None or not w.get("why")): sys.exit("a week that was not counted has no numbers, and says why: " + w["from"])
    if w["counted"] is True and (len(w["steps"]) != 5 or any(type(n) is not int or n < 0 for n in w["steps"])): sys.exit("a week that was counted has five numbers: " + w["from"])
fold = lambda n: "few" if n < 5 else n  # a number under 5 does not go into the page, not even into its source
for w in d["weeks"]:
    if w["counted"] is True: w.update(steps=[fold(n) for n in w["steps"]], sessions=fold(w["sessions"]), without_code=fold(w["without_code"]), out={k: fold(n) for k, n in w["out"].items()})
mu = d.get("made_up") is not False; mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode()
(H.parent / "numbers.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{"Made-up numbers: " if mu else ""}The five steps, week by week</title><meta name="description" content="A design for the console of riskmandate.ai."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}.vh{{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}}</style></head><body>
{'<header><p class="mu" id="top"><span>Made-up numbers, to draw this page. Nothing was counted.</span></p></header>' if mu else ""}
<main class="w"><div class="wk" role="group" aria-label="Which week"><button class="b2" type="button" id="prev">The week before</button><p id="week" aria-live="polite"></p><button class="b2" type="button" id="next">The week after</button></div>
<h1 id="h"></h1><p class="sub" id="sub"></p><p class="kpi" id="kpi"></p><section class="ch{" made" if mu else ""}" id="chart" aria-label="People in each step"></section>
<div id="more"><ul class="facts" id="facts"></ul><details><summary>The same as a table</summary><div class="tb" id="table" tabindex="0" role="region" aria-label="The numbers as a table"></div></details></div>
<p class="sub">There is no target. Dinis Cruz sets one after two weeks of counting. “People” means browsers with their own random code: one person with a phone and a computer counts as two.</p></main>
<script>{{const DATA={json.dumps(d).replace("</", "<\\/")}
{T("page.js")}}}</script></body></html>
"""); print("numbers.html", (H.parent / "numbers.html").stat().st_size, "made up" if mu else "REAL")
