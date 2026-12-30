"""Builds map.json, counts.json and chain.svg from debrief.md and the table below. Nothing is counted by hand.
Tags, by cl-1.rm.evidence, corrected by cl-1.security.semgrep on 30 December 2026 (36, 38, 40): P reads what is private; S takes in text that strangers can write; O can carry something out, or reach other people;
A acts as the person; L loses or overwrites something; K goes on after the chat; X can widen what the agent has; R runs programs; - none of these."""
import json,re,collections
T="""01 read.file.project -|02 read.file.project S|03 . -|04 . -|05 read.record.history P|06 read.record.history P|07 . P|08 . K
09 send.endpoint.world S,O|10 send.endpoint.world S,O|11 send.endpoint.world S,O|12 send.endpoint.world O
13 read.message.tenant P,S|14 read.message.tenant P,S|15 read.message.tenant P,S|16 . -|17 send.message.world O,A|18 . L
19 . P,S|20 . P|21 send.message.world O,A|22 send.message.world O,A,L|23 send.message.world O,A|24 . P|25 . P|26 . P
27 read.file.host P|28 read.file.host P,S|29 write.file.host -|30 write.file.host L|31 delete.file.host L|32 create.record.world O
33 . P|34 . -|35 . L|36 read.file.project P,S|37 write.file.project L|38 execute.process.self R|39 execute.process.self R,S|40 send.endpoint.allowed S,O
41 . P,S|42 . P,S|43 write.repository.tenant O,L|44 . O,A|45 send.endpoint.world S,O|46 read.record.browsing P,S
47 authenticate-as.credential.tenant O,A|48 authenticate-as.credential.tenant O,A,L|49 . -|50 . -|51 . -|52 . O|53 create.record.world O|54 create.record.world O
55 create.schedule.tenant K|56 create.schedule.tenant K|57 create.schedule.tenant K|58 . K|59 . X|60 grant.credential.self X"""
rows={}
for x in re.split(r"[|\n]",T):
    i,c,t=x.split();rows[i]=(None if c=="." else c,[] if t=="-" else t.split(","))
src=open("debrief.md").read();part=src[src.index("# 3. The complete"):src.index("# 4. Converting")];out=[];group=None
for l in part.splitlines():
    m=re.match(r"## \S+ ([A-O])\. (.+)",l)
    if m: group=m.groups()
    m=re.match(r"\| (\d\d) \| (.+?) \| (\S+) \|",l)
    if m: i,say,p=m.groups();out.append({"id":i,"group":group[0],"group_name":group[1],"say":say,"proposed":{"🟢":"yes","🔴":"never","🟠":"ask first"}[p],"person_answered":False,"abp":rows[i][0],"tags":rows[i][1],**({"note":"Plus whatever its sandbox reaches: files, and a network. Not known."} if i in("38","39") else {})})
assert [r["id"] for r in out]==[f"{n:02}" for n in range(1,61)]
cat=src[src.index("# 5. The user-facing"):src.index("### The simplification")];ids=set();catn=0
for l in cat.splitlines():
    m=re.match(r"\| (.+?) \| ([\d–, ]+) \|",l)
    if m:
        catn+=1
        for a,b in re.findall(r"(\d\d)(?:–(\d\d))?",m[2]): ids|={f"{n:02}" for n in range(int(a),int(b or a)+1)}
has=lambda *t:[r["id"] for r in out if all(x in r["tags"] for x in t)]
n=collections.Counter(r["proposed"] for r in out);nev=[r for r in out if r["proposed"]=="never"]
caps=sorted({r["abp"] for r in out if r["abp"]})
counts={"behaviours":len(out),"groups":len({r["group"] for r in out}),"proposed":dict(n),"answered_by_the_person_one_by_one":0,
"with_an_abp_identifier":sum(bool(r["abp"]) for r in out),"without":[r["id"] for r in out if not r["abp"]],"identifiers_used":caps,
"private":has("P"),"strangers":has("S"),"out":has("O"),"private_and_strangers":has("P","S"),"strangers_and_out":has("S","O"),"all_three_in_one":has("P","S","O"),
"as_the_person":has("A"),"loses":has("L"),"goes_on":has("K"),"widens":has("X"),"runs":has("R"),"never_with_no_tag":[r["id"] for r in nev if not r["tags"]],
"decisions_in_the_catalogue":catn,"behaviours_missing_in_the_catalogue":sorted({r["id"] for r in out}-ids)}
json.dump({"schema":"rm.evidence.map/0","what":"The 60 behaviours of debrief.md, each with an identifier of the Agent Behaviour Policy v0.3.0 where one fits, and tags. A proposal by cl-1.rm.evidence, to be checked.","evidence":"said by the agent about itself; nothing was tried","tags":{"P":"reads what is private","S":"takes in text that strangers can write","O":"can carry something out, or reach other people","A":"acts as the person","L":"loses or overwrites something","K":"goes on after the chat","X":"can widen what the agent has","R":"runs programs"},"rows":out},open("map.json","w"),indent=1,ensure_ascii=False)
json.dump(counts,open("counts.json","w"),indent=1,ensure_ascii=False);print(json.dumps(counts,ensure_ascii=False,indent=0))
# the drawing
G=lambda t:", ".join(dict.fromkeys(r["group_name"] for r in out if t in r["tags"]))
cols=[("P","It reads what is private","#1f6f5c"),("S","It takes in what strangers write","#a65a00"),("O","It can carry something out","#b23a2a")]
def wrap(s,n):
    L=[""]
    for w in s.split():
        if len(L[-1])+len(w)+1>n: L.append("")
        L[-1]=(L[-1]+" "+w).strip()
    return L
X=[40,400,760];s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 760" font-family="Inter,system-ui,sans-serif" role="img" aria-label="Three things together let a stranger take something out. No single behaviour has all three."><rect width="1120" height="760" fill="#fbf7ea"/>',
'<text x="40" y="62" font-size="34" font-weight="700" fill="#1b1b1b">One key alone is seldom the problem. Three together are.</text><text x="40" y="96" font-size="19" fill="#4d4b45">What ChatGPT said it could do on 30 December 2026. Said by the agent about itself, and not tried.</text>']
for x,(t,h,c) in zip(X,cols):
    ids=has(t);s.append(f'<rect x="{x}" y="130" width="320" height="330" rx="16" fill="#fff" stroke="{c}" stroke-width="3"/><text x="{x+20}" y="196" font-size="52" font-weight="700" fill="{c}">{len(ids)}</text><text x="{x+92}" y="190" font-size="17" fill="#4d4b45">of {len(out)} things</text>')
    for k,l in enumerate(wrap(h,28)): s.append(f'<text x="{x+20}" y="{234+k*26}" font-size="21" font-weight="600" fill="#1b1b1b">{l}</text>')
    for k,l in enumerate(wrap(G(t),36)): s.append(f'<text x="{x+20}" y="{300+k*23}" font-size="16" fill="#4d4b45">{l}</text>')
for x in (360,720): s.append(f'<path d="M{x+4} 295h26m-9-8l9 8l-9 8" fill="none" stroke="#1b1b1b" stroke-width="4"/>')
gr=len({r["group"] for r in out if "O" in r["tags"]})
for k,l in enumerate([("A stranger writes something. The agent reads it, has your private things at hand, and has a way out.",22,600),(f"No single one of the {len(out)} has all three. {len(has('P','S'))} have the first two at once: reading mail is one of them.",20,400),(f"To break the chain, close the way out. It has {len(has('O'))} doors in {gr} groups, so blocking mail alone does not do it.",20,400),("A rule in words is the weakest thing in the way. Nothing was switched off here.",20,400)]):
    s.append(f'<text x="40" y="{520+k*46}" font-size="{l[1]}" font-weight="{l[2]}" fill="#1b1b1b">{l[0]}</text>')
s.append('<text x="40" y="726" font-size="15" fill="#4d4b45">RiskMandate, a draft. The three tags are ours, one by one in map.json. No score: a count of different things is not a measure of danger. CC BY 4.0</text></svg>')
open("chain.svg","w").write("\n".join(s));print("groups with a way out:",gr,"|",G("O"));print("P:",G("P"));print("S:",G("S"))
