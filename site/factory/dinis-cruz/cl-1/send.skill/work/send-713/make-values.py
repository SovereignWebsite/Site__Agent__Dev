import sys,json,hashlib;sys.path.insert(0,'.')
import maker as m
from cryptography.hazmat.primitives.asymmetric import rsa,ec,padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
K=bytes(range(32));N=bytes(range(32,44));SALT=bytes(range(16));T='A made-up text.';sh=lambda b:hashlib.sha256(b).hexdigest();u=lambda b:len(b).to_bytes(2,'big')
W='maple otter lemon ridge cobalt wind'
import os
o=os.urandom;m.os.urandom=lambda n:SALT if n==16 else o(n);pw=m.seal(T,18,words=W,nonce=N);m.os.urandom=o
WHEN=1798675200
def card(enc,sig,name):
    d=m.der(enc);b=bytes([2,0])+u(d)+d+b'\1'+m.point(sig)+WHEN.to_bytes(4,'big')+bytes([len(name)])+name.encode();return b+m.sign(sig,b'send.sgit.ai card v2\n'+b)
P=[(rsa.generate_private_key(65537,4096),ec.generate_private_key(ec.SECP256R1())) for _ in 'ab']
A,B=[card(r.public_key(),e,n) for (r,e),n in zip(P,('Made-up Alba','Made-up Bruno'))]
def info(c):
    d,p=m.parse(c);i=m.cardid(d,p).hex();return dict(card=c.hex(),name=c[4+len(d)+1+65+4+1:-64].decode(),when=WHEN,id=i,to_compare=' '.join(i[x:x+4] for x in range(0,32,4)),short='sha256:'+sh(d)[:16])
d,p=m.parse(B)
s13=None
orig=m.AESGCM
s13=m.seal(T,19,pub=P[1][0].public_key(),key=K,nonce=N);rsablock=s13[13:525]
LT='A made-up letter.';t=LT.encode()
rec=bytes([1,3])+WHEN.to_bytes(4,'big')+m.cardid(*m.parse(A))+m.cardid(d,p)+m.sha(b'send.sgit.ai letter v1\n'+u(A)+A+t)+bytes(range(48,64))+bytes(16)+b'\0\0'
rec+=m.sign(P[0][1],b'send.sgit.ai signed v1\n'+rec)
inner=(u(A)+A+u(rec)+rec+u(t)+t).ljust(1920,b'\0');head=b'\1'+m.sha(d)[:8]
let=b'letter.'+head+rsablock+N+AESGCM(K).encrypt(N,inner,b'send.sgit.ai letter v1\n'+head)
json.dump({
"about":"Fixed values to test a program that makes pictures of SGit Send: https://send.sgit.ai/agents/make/. All names, words and texts are made up. The private keys were never written down, so nothing here opens anything, and nobody should write to these cards. Bytes are in hex.",
"key":K.hex(),"nonce":N.hex(),
"with_a_passphrase":{"text":T,"words":W,"salt":SALT.hex(),"secret":pw.hex()},
"for_one_key":{"text":T,"for_card":"bruno","rsa_block":rsablock.hex(),"note":"RSA-OAEP gives other bytes each time. Put this block in place of yours, and the rest has to be the same.","secret_length":len(s13),"secret_sha256":sh(s13)},
"cards":{"alba":info(A),"bruno":info(B)},
"letter":{"text":LT,"from_card":"alba","for_card":"bruno","when":WHEN,"first_number":bytes(range(48,64)).hex(),"second_number":bytes(16).hex(),"record_without_signature":rec[:-64].hex(),"record_signature":rec[-64:].hex(),"inside_sha256":sh(inner),"rsa_block":"the one of for_one_key","letter_length":len(let),"letter_sha256":sh(let)}
},open('test-values.json','w'),indent=1)
