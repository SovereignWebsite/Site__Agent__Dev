#!/usr/bin/env python3
"""Makes how-it-works.html. The example is read from the data of rm-29, so the two pages can not disagree. Stops above 500 words.  Apache 2.0."""
import base64, html, json, pathlib, re, sys
H = pathlib.Path(__file__).parent; T = lambda n: (H / n).read_text(); E = html.escape; RM = "https://riskmandate.ai/"
d = json.loads((H.parents[2] / "rm-29/work/src/data/claude-gmail-connector.json").read_text()); rows = d["rows"]; asked = [r for r in rows if r["asked"] == "asked"]; rest = [r for r in rows if r["asked"] != "asked"]
mark = "data:image/svg+xml;base64," + base64.b64encode((H / "riskmandate-mark.svg").read_bytes()).decode()
def keys(on): return "".join(f'<li><span>{E(r["short"])}</span></li>' for r in on)
way = "".join(f"<dt>{E(r['short'])}</dt><dd>{E(r['way'])}</dd>" for r in rest)
main = f"""<div class="w in"><h1>How it works, and what it does not do</h1><p>An AI agent can often do more than you asked it to. We help you to see the difference, and to write it down. Here is one agent: Claude, with your Gmail connected.</p></div>
<section class="four"><div class="w"><ol>
<li><div><h2>What it can do</h2><p>We call this the grant. It comes from the permissions and the tools that it has, and not from what you say to it.</p></div><ul class="k">{keys(rows)}</ul></li>
<li><div><h2>What you asked for</h2><p>This is the mandate. Only you know it. In our example, a person wants help with finding things.</p></div><ul class="k">{keys(asked)}</ul></li></ol></div></section>
<section class="no"><div class="w"><h2>What our picture does not do</h2><ul><li>It stops nothing by itself. It is a description, and a rule in words.</li><li>Sent as a photo, it loses what is inside. Send it as a file.</li><li>It gives no score. The same agent can be right for one person, and wrong for another.</li><li>It does not know what we do not know. Then it says “not known”.</li></ul></div></section>
<section class="four"><div class="w"><ol>
<li><div><h2>The rest</h2><p>It can, and nobody asked for it. This is the gap, and the part to look at.</p></div><ul class="k">{keys(rest)}</ul></li>
<li><div><h2>What is in the way</h2><p>For each thing in the gap: nothing, a rule in words, a setting, or a limit from outside. A rule in words holds only if the agent keeps to it. A setting holds until somebody changes it, and in some modes it does not ask. A limit from outside holds, whatever the agent is told.</p><small>From the makers’ pages, read on 29 December 2026. <a href="../../rm-29/work/claude-gmail-connector.html">The sources</a></small></div><dl class="way">{way}<dt class="ex">An example of a limit from outside</dt><dd>Google has a permission that only reads Gmail. An agent with that one can not send, change or delete there, because Google refuses. This connector asks for more. And another tool can still pass on what was read. <a href="../../rm-20/work/comparison.html">How we know</a></dd></dl></li></ol></div></section>
<section class="w end"><h2>The four together</h2><p>Written down for one agent, they are its Agent Behaviour Policy, or ABP. You correct it, because the mandate is yours. What you leave with is a licence to operate: what this agent may do, what it should ask first, and what you never want.</p><p>Then you switch off what you do not want. That is the step that stops something.</p><a class="go" href="{RM}">Try it with your own agent</a></section>"""
n = len(re.sub(r"<[^>]+>", " ", main).split()); print(n, "words")
if n > 500: sys.exit("more than 500 words")
(H.parent / "how-it-works.html").write_text(f"""<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>How it works, and what it does not do. RiskMandate, a design</title><meta name="description" content="A design for riskmandate.ai. It is not live."><meta name="robots" content="noindex"><link rel="icon" href="{mark}"><style>
{T("base.css")}{T("page.css")}</style></head><body>
<header class="top"><div class="w"><a class="brand" href="{RM}"><img src="{mark}" alt="" width="26" height="26">RiskMandate</a><nav aria-label="Main"><a href="{RM}agent-behaviour-policy.html">Behaviour policies</a></nav></div></header>
<main>
{main}
</main><footer class="foot"><div class="w"><p>A design for riskmandate.ai. It is not live. The example is a stand-in, until its new behaviour policy is written.</p><p>Words: CC BY 4.0. Code: Apache 2.0.</p></div></footer></body></html>
""")
