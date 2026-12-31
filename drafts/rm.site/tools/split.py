import subprocess,sys
W,O=sys.argv[1:3]
g=lambda *a:subprocess.run(['git','-C',W,'diff','--cached','--no-color',*a],capture_output=True,text=True,check=True).stdout
A,B=[],[]; bins=[]
for l in g('--numstat').split('\n')[:-1]:
    a,d,f=l.split('\t')
    if a=='-': bins.append(f); (len(sys.argv)>3) and A.append(f); continue
    ch=[x for x in g('-U0','--',f).split('\n')[4:] if x[:1] and x[0] in '+-' and not x.startswith(('+++','---'))]
    (B if f.endswith('.html') and all('1.41.3' in x for x in ch) else A).append(f)
open(O+'/1-to-read.patch','w').write(g('--binary','--',*A)); open(O+'/2-the-version-on-each-page.patch','w').write(g('--',*B)); print(len(A),len(B),bins)
