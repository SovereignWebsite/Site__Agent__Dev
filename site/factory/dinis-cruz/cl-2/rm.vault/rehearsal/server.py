# A stand-in for the vault server, for a rehearsal in a namespace without a network. Remembers the first write key of a vault.
import json,sys,hashlib,base64
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from urllib.parse import unquote,urlparse,parse_qs
from sgit_ai.network.api.Vault__API__In_Memory import Vault__API__In_Memory
api=Vault__API__In_Memory().setup(); owner={}; log=open(sys.argv[2],'a',buffering=1)
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def go(s):
        u=urlparse(s.path); p=[unquote(x) for x in u.path.split('/')][3:]; n=int(s.headers.get('content-length') or 0); body=s.rfile.read(n)
        act=p[0] if p else ''; wk=s.headers.get('x-sgraph-vault-write-key'); code,out=200,None
        try:
            if act=='presigned' or len(p)<2: code,out=404,{'detail':'presigned_not_available'}
            else:
                v=p[1]; ops=json.loads(body).get('operations',[]) if act=='batch' else []
                w=act in('write','delete','destroy') or any(o.get('op')!='read' for o in ops)
                if w and (not wk or owner.setdefault(v,hashlib.sha256(wk.encode()).hexdigest())!=hashlib.sha256(wk.encode()).hexdigest()): code,out=403,{'detail':'write key mismatch'}
                elif act=='batch': out=api.batch(v,wk,ops)
                elif act=='read':
                    try: out=api.read(v,p[2])
                    except RuntimeError: code,out=404,{'detail':'not found'}
                elif act=='write': out=api.write(v,p[2],wk,body)
                elif act=='delete': out=api.delete(v,p[2],wk)
                elif act=='destroy': out=api.tombstone_vault(v,wk)
                elif act=='list': out={'files':api.list_files(v,parse_qs(u.query).get('prefix',[''])[0])}
                else: code,out=404,{'detail':act}
        except RuntimeError as e: code,out=403,{'detail':str(e)}
        b=out if isinstance(out,bytes) else json.dumps(out).encode(); log.write(f'{s.command} {act} {code} write={bool(wk)}\n')
        s.send_response(code); s.send_header('content-length',str(len(b))); s.end_headers(); s.wfile.write(b)
    do_GET=do_POST=do_PUT=do_DELETE=go
ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
