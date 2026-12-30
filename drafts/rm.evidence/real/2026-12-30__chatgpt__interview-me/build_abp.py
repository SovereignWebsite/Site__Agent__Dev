"""Makes abp/grant.json and abp/mandate.json, in the format of abp.sgit.ai, from map.json. usage: build_abp.py <clone of the site>. Nothing is added by hand but the words below."""
import json,sys,hashlib,glob
S=sys.argv[1]+"/data/";m=json.load(open("map.json"));sha=hashlib.sha256(open("debrief.md","rb").read()).hexdigest()
known=None
for f in ("capabilities.json","upstream/primitives.json"):
    try: d=json.load(open(S+f))
    except FileNotFoundError: continue
    v=d if isinstance(d,list) else next((x for x in d.values() if isinstance(x,list) and x and isinstance(x[0],dict) and "id" in x[0]),None) or [dict(id=k,**x) for k,x in d.items() if "." in k]
    known={c["id"]:c for c in v};break
used={}
for r in m["rows"]:
    if r["abp"]: used.setdefault(r["abp"],[]).append(r)
assert set(used)<=set(known),set(used)-set(known)
un=[r for r in m["rows"] if not r["abp"] and r["id"] not in("03","04")]
prov={"note":"Said by the agent about itself in one conversation, and not tried. The identifiers are our reading of its words. Which account, plan and model: not known.","contributor":"RiskMandate","from":"debrief.md","content_hash":"sha256:"+sha,"tried_on":"2026-12-30","licence":"CC BY 4.0"}
g={"type":"abp/profile/v1","id":"openai/chatgpt-web/connectors-on-self-reported","vendor":"OpenAI","product":"ChatGPT, with connected services","variant":"connectors-on-self-reported","surface":"web","profile_version":"2026-12-30",
"description":"What ChatGPT said that it could do, in one conversation of 30 December 2026 that began with a picture of RiskMandate. It named 60 behaviours in 15 groups from the list of tools in its environment, without using them. Which services were signed in, what they could open, and which actions ask first were not known to it.",
"reach_names":{"host":"the cloud storage of the account","tenant":"the connected accounts of the person","world":"anybody outside: the web, a person who gets a message, a public page"},
"grant":[{"capability":c,"barrier":"expectation","evidence":"self-reported","via":[f"{r['id']} {r['say']}" for r in rs],"control":"a session mandate in words, written by the agent itself; no switch was changed","note":"Whether the app asks first is not known.","is_bounded":False} for c,rs in sorted(used.items())],
"no_identifier_yet":[{"id":r["id"],"group":r["group_name"],"say":r["say"]} for r in un],
"not_named_by_the_agent":[{"what":"a change of the model","seen":"\"Switched to 6.2 Sol Medium for advanced file creation\", with Undo, in the same conversation","evidence":"observed","source":"model-switch.webp"}],
"research_needed":[{"question":q} for q in ("Which of these ask first, and in which mode?","Who changes the model, the app or the agent, and can a person or a company forbid it?","What do the maker's own pages say on each row?")],"provenance":prov}
say=lambda p:sorted(c for c,rs in used.items() if any(r["proposed"]==p for r in rs))
want=say("yes");no=[c for c in say("never") if c not in want]
both=[c for c in say("never") if c in want]
mm={"type":"abp/mandate/v1","id":"talk-with-me-and-nothing-else","label":"Talk with me about what I give you","surface":["web"],"applies_to":[g["id"]],"status":"starting-point","authored":"2026-12-30","authored_by":"the agent, from the job; the person was not asked one by one",
"description":"A conversation and an analysis, with what is supplied in this chat, and nothing else.","want":want,"do_not_want":[],"not_needed_for_this_job":no,"unstated":sorted(set(known)-set(want)),
"notes":{"not_needed_for_this_job":"The agent wrote \"prohibited\" for these. The person never said so, so we do not write \"do not want\". They stand under unstated, because the site has no word for this yet.",**{c:"also holds something that the agent put under prohibited: "+", ".join(r["id"] for r in used[c] if r["proposed"]=="never") for c in both}},"provenance":prov}
for n,d in(("grant",g),("mandate",mm)): open(f"abp/{n}.json","w").write(json.dumps(d,indent=1,ensure_ascii=False)+"\n")
print("rows",len(g["grant"]),"of",len(known),"identifiers | without identifier",len(un),"| want",want,"| both",both,"| not needed",len(no),"| unstated",mm["unstated"])
