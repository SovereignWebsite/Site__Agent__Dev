# Compares the live site with the commit: every file of site/, with only what the build adds taken away again (bar, chip, stylesheet, ?v=)
import subprocess,hashlib,re,sys,os
from concurrent.futures import ThreadPoolExecutor
R='/home/user/sovereignwebsite/rmtry'; H='https://riskmandate-try.tool.sovereignweb.site/'
files=[f for f in subprocess.run(['git','-C',R,'ls-tree','-r','--name-only',sys.argv[1],'site/'],capture_output=True,text=True).stdout.split('\n') if f]
def undo(f,b):
    if not f.endswith(('.html','.mjs','.js')): return b
    s=b.decode()
    if f.endswith('.html'):
        s=re.sub(r'<nav class="sws-top"[\s\S]*?</nav>\n?','',s); s=re.sub(r'<footer class="sws-version-foot">.*?</footer>\n?','',s); s=re.sub(r'<a class="sws-version"[^>]*>[^<]*</a>\n?','',s); s=re.sub(r'<link rel="stylesheet" href="/assets/sws-version\.css[^"]*">\n?','',s)
    return re.sub(r'\?v=[0-9a-f]+','',s).encode()
def norm(f,b): return re.sub(rb'\s+',b' ',b).strip() if f.endswith('.html') else b
def one(f):
    want=subprocess.run(['git','-C',R,'show',f'{sys.argv[1]}:{f}'],capture_output=True).stdout; p=f[5:]
    if p=='CNAME': return f,'skip'
    u=H+(p[:-10] if p.endswith('index.html') else p); r=subprocess.run(['curl','-s','--max-time','40','-w','%{http_code}',u],capture_output=True).stdout; code,b=r[-3:],r[:-3]
    if code!=b'200': return f,'HTTP '+code.decode()
    if b==want: return f,'same'
    return f,'same without the additions of the build' if norm(f,undo(f,b))==norm(f,undo(f,want)) else 'DIFFERENT'
with ThreadPoolExecutor(8) as e: out=list(e.map(one,files))
c={}
for f,r in out: c[r]=c.get(r,0)+1
print(c); [print(r,f) for f,r in out if r.startswith(('HTTP','DIFF'))][:0]
for f,r in out:
    if r.startswith(('HTTP','DIFF')): print(r,f)
