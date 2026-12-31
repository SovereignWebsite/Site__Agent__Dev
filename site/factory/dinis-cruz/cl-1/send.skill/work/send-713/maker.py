import os,sys,zlib,math,json,hashlib,struct,time,base64,unicodedata,random
from PIL import Image
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.asymmetric import rsa,ec,padding,utils
from cryptography.hazmat.primitives import hashes,serialization as ser
sha=lambda b:hashlib.sha256(b).digest();b64=lambda b:base64.urlsafe_b64encode(b).decode().rstrip('=')
def crc16(b):
    s=0xffff
    for x in b:
        s^=x<<8
        for _ in range(8):s=((s<<1)^0x1021 if s&0x8000 else s<<1)&0xffff
    return s.to_bytes(2,'big')
def seal(text,kind=17,name=b'',end=0,words=None,pub=None,key=None,nonce=None):
    q=0 if not end else math.ceil(end/900);head=bytes([kind])+q.to_bytes(3,'big')+b'\0';key=key or os.urandom(32);nonce=nonce or os.urandom(12)
    if kind==17:head2=head+key;aad=head
    if kind==18:
        salt=os.urandom(16);w=' '.join(unicodedata.normalize('NFC',words).split());key=hashlib.pbkdf2_hmac('sha256',w.encode(),b64(salt).encode(),600000,32);head2=head+salt;aad=head
    if kind==19:
        der=pub.public_bytes(ser.Encoding.DER,ser.PublicFormat.SubjectPublicKeyInfo);head2=head+sha(der)[:8]+pub.encrypt(key,padding.OAEP(padding.MGF1(hashes.SHA256()),hashes.SHA256(),None));aad=head2
    b=head2+nonce+AESGCM(key).encrypt(nonce,bytes([len(name)])+name+text.encode(),aad);return b+crc16(b)
E=[1]
for _ in range(600):e=E[-1]<<1;E.append(e^0x11d if e&256 else e)
LG={E[i]:i for i in range(255)};mul=lambda a,b:E[(LG[a]+LG[b])%255] if a and b else 0
G=[1]
for i in range(64):
    n=G+[0]
    for j,c in enumerate(G):n[j+1]^=mul(c,E[i])
    G=n
def envelope(d):n=len(d).to_bytes(2,'big');return n+zlib.crc32(b'\1'+n+d).to_bytes(4,'big')+d
def parity(m):
    w=list(m)+[0]*64
    for i in range(len(m)):
        c=w[i]
        if c:
            for j in range(1,65):w[i+j]^=mul(G[j],c)
    return bytes(w[-64:])
def coded(d,T,steps=None):
    B=max(1,math.ceil(T/255));L=T//B;p=envelope(d).ljust(B*(L-64),b'\0');assert len(p)==B*(L-64);o=bytearray(T);par=[]
    for b in range(B):
        m=p[b*(L-64):(b+1)*(L-64)];r=parity(m);par.append(r)
        for i,v in enumerate(m+r):o[i*B+b]=v
    before=bytes(o);s=0x5347;pat=bytearray()
    for i in range(T):s^=s<<13&0xffffffff;s^=s>>17;s^=s<<5&0xffffffff;pat.append(s&255);o[i]^=s&255
    if steps is not None:steps.update(before=before,par=par,pat=bytes(pat))
    return bytes(o)
COL=[(11,31,51),(20,184,166),(245,158,11),(246,242,233)]
def grid(n):
    best=None
    for R in range(8,161):
        D=8
        while True:
            T=(R*D-40)//4;B=max(1,math.ceil(T/255));L=T//B
            if L>64 and B*(L-64)-6>=n:break
            D+=8
        c=min(936//(D+20),640//(R+4))
        if not best or c>best[0]:best=(c,R,D)
    return best
def cells(d,R,D):
    T=(R*D-40)//4;k=[0 if x=='1' else 3 for x in '00011110'*3]+[0,1,2,3]*2
    for b in coded(d,T):k+=[b>>6,b>>4&3,b>>2&3,b&3]
    return k+[3]*(R*D-8-len(k))+[0,1,2,3]*2
def strip(d,f,g=None,size=(1080,1350)):
    c,R,D=g or grid(len(d));im=Image.new('RGB',size,COL[3]);px=im.load();x0=(size[0]-(D+20)*c)//2+2*c;y0=(size[1]-(R+4)*c)//2+2*c
    def cell(X,Y,h,k):
        im.paste(COL[k],(x0+X*c,y0+Y*c,x0+(X+1)*c,y0+(Y+h)*c))
    for q in(0,1,2,4,6):cell(q,0,R,0);cell(D+15-q,0,R,0)
    for i,v in enumerate(cells(d,R,D)):cell(8+i//R,i%R,1,v)
    im.save(f);return c,R,D
der=lambda k:k.public_bytes(ser.Encoding.DER,ser.PublicFormat.SubjectPublicKeyInfo);point=lambda k:k.public_key().public_bytes(ser.Encoding.X962,ser.PublicFormat.UncompressedPoint)
def sign(k,b):r,s=utils.decode_dss_signature(k.sign(b,ec.ECDSA(hashes.SHA256())));return r.to_bytes(32,'big')+s.to_bytes(32,'big')
SP=bytes.fromhex('3059301306072a8648ce3d020106082a8648ce3d030107034200')
def card(enc,sig,name):
    d=der(enc);b=bytes([2,0])+len(d).to_bytes(2,'big')+d+b'\1'+point(sig)+int(time.time()).to_bytes(4,'big')+bytes([len(name.encode())])+name.encode();return b+sign(sig,b'send.sgit.ai card v2\n'+b)
def cardid(enc_der,pt):return sha(b'send.sgit.ai compare v2\n'+enc_der+SP+pt)[:16]
def parse(c):n=int.from_bytes(c[2:4],'big');d=c[4:4+n];return d,c[5+n:70+n]
def letter(mycard,sig,theircard,text):
    d,p=parse(theircard);md,mp=parse(mycard);t=text.encode();u=lambda b:len(b).to_bytes(2,'big')
    rec=bytes([1,3])+int(time.time()).to_bytes(4,'big')+cardid(md,mp)+cardid(d,p)+sha(b'send.sgit.ai letter v1\n'+u(mycard)+mycard+t)+os.urandom(16)+bytes(16)+b'\0\0'
    rec+=sign(sig,b'send.sgit.ai signed v1\n'+rec)
    inner=(u(mycard)+mycard+u(rec)+rec+u(t)+t).ljust(1920,b'\0');key,nonce=os.urandom(32),os.urandom(12);head=b'\1'+sha(d)[:8]
    return b'letter.'+head+ser.load_der_public_key(d).encrypt(key,padding.OAEP(padding.MGF1(hashes.SHA256()),hashes.SHA256(),None))+nonce+AESGCM(key).encrypt(nonce,inner,b'send.sgit.ai letter v1\n'+head)
def bits(vals,b,data):          # low b bits of samples
    acc=have=0;i=0
    for x in data:
        acc=(acc<<8|x)&0xffffff;have+=8
        while have>=b:have-=b;vals[i]=vals[i]>>b<<b|acc>>have&((1<<b)-1);i+=1
    if have:vals[i]=vals[i]>>b<<b|(acc<<b-have)&((1<<b)-1)
def filepic(name,data,f,keypart=None,d=2,W=1000,top=373):
    key,nonce=os.urandom(32),os.urandom(12);j=json.dumps({'filename':name}).encode();body2=nonce+AESGCM(key).encrypt(nonce,b'SGMETA\0'+len(j).to_bytes(4,'big')+j+data,None)
    kp=(keypart(b64(key)) if keypart else b64(key)).encode();body=kp+body2;rows=max(1,math.ceil(len(body)*8/(W*3*(8-d))));H=top+rows+1
    row=lambda:bytearray(os.urandom(W*3));img=bytearray(bytes([240,238,230])*(W*top));b=bytearray(os.urandom(W*rows*3))
    if d:
        for i in range(len(b)):b[i]=b[i]&(255>>d)|(1<<7)
    bits(b,8-d,body);h=row();bits(h,6,b'SGFP'+bytes([1,d])+struct.pack('>IIIH',top,W,len(body2),len(kp))+sha(body));Image.frombytes('RGB',(W,H),bytes(img+b+h)).save(f)
if __name__=='__main__':
    O='out/';t='A made-up text. é🙂'
    enc=rsa.generate_private_key(65537,4096);sig=ec.generate_private_key(ec.SECP256R1());me=card(enc.public_key(),sig,'Ana, made up');e2=rsa.generate_private_key(65537,4096);s2=ec.generate_private_key(ec.SECP256R1());ben=card(e2.public_key(),s2,'Ben, made up')
    open(O+'enc.pem','wb').write(enc.private_bytes(ser.Encoding.PEM,ser.PrivateFormat.PKCS8,ser.NoEncryption()));open(O+'words.txt','w').write('maple otter lemon ridge cobalt wind')
    print(strip(seal(t,end=time.time()+7*86400),O+'open.png'),strip(seal(t,18,words='maple otter  lemon ridge cobalt wind'),O+'words.png'),strip(seal(t,19,pub=enc.public_key()),O+'person.png'),strip(b'card.'+me,O+'card.png'))
    L=b'wxyz';w=seal(t,name=L);strip(b'part.'+L+w[:5]+w[37:],O+'part.png');strip(b'key.'+L+w[5:37],O+'key.png')
    tc=open(sys.argv[1],'rb').read();print('letter',strip(letter(me,sig,tc,t),O+'letter.png'))
    filepic('made-up.csv',b'a,b\n1,2\n',O+'file.png');filepic('made-up.csv',b'a,b\n1,2\n'*900,O+'file-person.png',lambda k:'s.'+b64(seal(k,19,name=b'key',pub=enc.public_key())),0)
    sys.exit(0)
