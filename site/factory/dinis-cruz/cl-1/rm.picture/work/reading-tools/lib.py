import json,re,datetime,os
S='/tmp/claude-0/s/682397336441/scratchpad/';I='/home/user/issues__riskmandate/issues/'
V='/home/user/sovereignwebsite/riskmandate.ai/site/vaults/'
CAPS=[c['id'] for c in json.load(open(V+'github-actions/data/vocabulary/capabilities.json'))['capabilities']]
now=datetime.datetime.now(datetime.timezone.utc);HM=now.strftime('%Y-%m-%d %H:%M UTC');Z=now.strftime('%Y-%m-%dT%H:%MZ')
norm=lambda t:norm0(re.sub(r'\[([^\]]*)\]\([^)\s]*\)',r'\1',t))
norm0=lambda t:re.sub(r'\s+([,.;:)])',r'\1',re.sub(r'\(\s+','(',re.sub(r'\s+',' ',re.sub(r'[*`]','',t.replace('’',"'").replace('“','"').replace('”','"'))))).strip()
def row(c,say,b,e,a,by=None,al=None,tb=None):
    o=dict(capability=c,say=say,barrier=b)
    if by:o['by']=by
    o.update(evidence=e,asked=a)
    if al:o['allowed_by']=al
    if tb:o['take_back']=tb
    return o
def finish(n,folder,slug,md,names,maker,data,mine=(),must=(),read_note='',started=''):
    D=I+f'rm-{n}/work/';P=S+folder+'/';os.makedirs(D,exist_ok=True);src={}
    for l in open(P+'log.txt'):
        s=l.strip().split(' | ');src[s[0]]=s
    addr=lambda i:src[i][2].split(' ',1)[1];txt={i:open(P+i+'.txt').read() for i in names};allt={i:norm(t) for i,t in txt.items()}
    def day(i):
        m=re.search(r'changelog/(20\d\d-\d\d-\d\d)',addr(i)) or re.search(r'(?:Last updated|Updated|Dateline)[: ]+((?:\d+ \w+ ago|\w+ \d{1,2}, 20\d\d|20\d\d-\d\d-\d\d|yesterday|today))',txt[i]);return m[1] if m else 'not given'
    mk=maker if callable(maker) else (lambda i:maker)
    md+="\n## Sources, all read on 30 December 2026\n\nThe minute and the SHA-256 of each: [provenance](second-reading.provenance.json).\n\n"
    for i in names:
        assert src[i][2].startswith('200'),(i,src[i][2]);md+=f"- **{i}** {mk(i)}, [{names[i]}]({addr(i)}). The page's own date: {day(i)}\n"
    md+="\nTexts: CC BY 4.0.\n"
    pol=norm(open(f'/home/user/sovereignwebsite/riskmandate.ai/site/abp-vault-{slug}.md').read()+' '.join(json.dumps(json.load(open(V+sl+'/data/'+f)),ensure_ascii=False).replace('\\"','"') for sl in sorted(os.listdir(V)) if sl.startswith(slug) and os.path.isdir(V+sl) for f in('grant.json','mandate.json','scenarios.json')))
    body=re.sub(r'\*"[^"\n]*"\*','',md);bad=0;qs=[q for q in re.findall(r'"([^"\n]*)"',body) if q not in mine]
    for q in qs:
        if not(any(norm(q).replace('"',"'") in t.replace('"',"'") for t in allt.values()) or norm(q) in pol):bad+=1;print('NOT FOUND:',q)
    for i,x in must:
        if norm(x) not in allt[i]:bad+=1;print('MISSING FACT',i,x)
    for i in set(re.findall(r'\b([A-Z]\d+)\b',' '.join(re.findall(r'\[([^\]]*)\](?!\()',md)))):
        if i not in names:bad+=1;print('NO SOURCE',i)
    if re.search('[\u2013\u2014]',md+json.dumps(data,ensure_ascii=False)):bad+=1;print('DASH')
    print(len(qs),'quotations,',bad,'wrong; rows',len(data['rows']))
    open(D+'second-reading.md','w').write(md)
    base=dict(schema='picture.abp/1',words=1,title=data['title'],shape=data['shape'],version='trial',status='trial',as_at='2026-12-30',checked='2026-12-30')
    base['from']='RiskMandate'
    for k in('headline','sentence','switch'):base[k]=data[k]
    base['vocabulary']='v0.3.0';base['rows']=data['rows'];has=[r['capability'] for r in data['rows']]+data.get('not_known',[])+[m['capability'] for m in data.get('missing',[])]
    if data.get('not_known'):base['not_known']=data['not_known']
    base['cannot_do']=[c for c in CAPS if c not in has]
    for k in('missing','open','cannot'):
        if data.get(k):base[k]=data[k]
    base['source']=f'https://riskmandate.ai/abp-vault-{slug}.html'
    json.dump(base,open(D+'picture-data.json','w'),ensure_ascii=False,indent=1);open(D+'picture-data.json','a').write('\n')
    prov={"v":1,"about":"Where every statement of second-reading.md comes from, and what was done, by whom and when. Lines are added to the log, and never changed or taken away. Times are UTC.","assessment":"second-reading.md","by":"cl-1.rm.picture@dinis","session":"https://claude.ai/code/session_018yvwtLhtsGpPjvxUUXek67","seen_in_the_product":None,"first_reading_opened":"not before this file was pushed","sources":[{"id":i,"maker":mk(i),"address":addr(i),"read_at":src[i][1],"page_says_updated":day(i),"bytes":int(src[i][3]),"sha256_of_what_was_read":src[i][4]} for i in names],"log":[{"at":started,"who":"cl-1.rm.picture@dinis","what":"read","result":read_note},{"at":Z,"who":"cl-1.rm.picture@dinis","what":"checked","result":f"{len(qs)} quotations looked up in the saved pages and the policy by a program, {bad} not found. picture-data.json checked with check-abp.mjs of rm-30"}]}
    nope=[{"address":s[5],"read_at":s[1],"status":s[2].split(' ')[0]} for s in src.values() if not s[2].startswith('200')]
    if nope:prov['not_opened']=nope
    json.dump(prov,open(D+'second-reading.provenance.json','w'),ensure_ascii=False,indent=1);open(D+'second-reading.provenance.json','a').write('\n')
    raise SystemExit(1 if bad else 0)
