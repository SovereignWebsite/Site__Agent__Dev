import json,subprocess,html,re,sys
def norm(t): return ' '.join(html.unescape(html.unescape(re.sub(r'<[^>]+>','',t))).replace('\\u003c','<').replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\\"','"').replace('\u00a0',' ').split())
for a in('claude','chatgpt'):
    j=json.load(open(f'/tmp/apps/{a}.json'))
    for x in j['best']+[j['stays']]:
        if not x['quote']: continue
        raw=subprocess.run(['curl','-sL','-A','Mozilla/5.0',x['page']],capture_output=True).stdout.decode('utf8','ignore'); t=norm(raw)
        print(a,'FOUND' if norm(x['quote']) in t else 'NOT FOUND',x['quote'][:70])
        if norm(x['quote']) not in t:
            k=norm(x['quote']).split()[2:6]; i=t.find(' '.join(k)); print('   near:',t[max(0,i-80):i+260] if i>=0 else 'nothing')
