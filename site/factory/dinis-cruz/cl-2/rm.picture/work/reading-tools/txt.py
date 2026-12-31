import sys,re,html
for f in sys.argv[1:]:
    t=open(f+'.html',errors='replace').read()
    if '<html' in t[:3000].lower() or '<!doctype' in t[:200].lower():
        t=re.sub(r'(?is)<(script|style|svg|noscript|nav|footer)\b.*?</\1>',' ',t);t=re.sub(r'(?i)<(br|/p|/li|/h\d|/tr|/div)[^>]*>','\n',t);t=re.sub(r'<[^>]+>',' ',t);t=html.unescape(t)
    t=re.sub(r'[ \t\xa0]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t);open(f+'.txt','w').write(t);print(f,len(t))
