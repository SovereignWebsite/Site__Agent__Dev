# finish a comparison: check quotations, write the file, add later sources and a log line
import json,re,sys
sys.path.insert(0,'/tmp/claude-0/s/682397336441/scratchpad')
from lib import *
def compare(n,folder,t,edit,later,result,first_text,maker,mine=()):
    D=I+f'rm-{n}/work/';P=S+folder+'/'
    d=json.load(open(D+'picture-data.json'));edit(d);json.dump(d,open(D+'picture-data.json','w'),ensure_ascii=False,indent=1);open(D+'picture-data.json','a').write('\n')
    al=norm(' '.join(open(P+f).read() for f in os.listdir(P) if f.endswith('.txt') and f!='log.txt')).replace('"',"'");ft=norm(first_text).replace('"',"'");me=norm(open(D+'second-reading.md').read()).replace('"',"'")
    bad=0
    for q in re.findall(r'"([^"\n]*)"',re.sub(r'\*"[^"\n]*"\*','',t)):
        k=norm(q).replace('"',"'")
        if q not in mine and k not in al and k not in ft and k not in me:bad+=1;print('NOT FOUND:',q)
    if re.search('[\u2013\u2014]',t):bad+=1;print('DASH')
    open(D+'comparison.md','w').write(t)
    p=json.load(open(D+'second-reading.provenance.json'));src={}
    for l in open(P+'log.txt'):
        s=l.strip().split(' | ');src[s[0]]=s
    for i in later:
        s=src[i];p.setdefault('sources_read_after_the_first_reading_was_opened',[]).append({"id":i,"maker":maker,"address":s[2].split(' ',1)[1],"read_at":s[1],"bytes":int(s[3]),"sha256_of_what_was_read":s[4]})
    p['log'].append({"at":Z,"who":"cl-1.rm.picture@dinis","what":"compared","result":result});json.dump(p,open(D+'second-reading.provenance.json','w'),ensure_ascii=False,indent=1);open(D+'second-reading.provenance.json','a').write('\n')
    print('comparison',bad,'wrong');raise SystemExit(1 if bad else 0)
