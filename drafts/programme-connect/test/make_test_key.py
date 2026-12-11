import json,hashlib
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization as s
k=rsa.generate_private_key(public_exponent=65537,key_size=4096)
open('test_priv.pem','wb').write(k.private_bytes(s.Encoding.PEM,s.PrivateFormat.PKCS8,s.NoEncryption()))
pub=k.public_key(); der=pub.public_bytes(s.Encoding.DER,s.PublicFormat.SubjectPublicKeyInfo)
fp='sha256:'+hashlib.sha256(der).hexdigest()[:16]
pem=pub.public_bytes(s.Encoding.PEM,s.PublicFormat.SubjectPublicKeyInfo).decode()
json.dump({"agent":"test","fingerprint":fp,"bundle":{"encrypt":pem}},open('test_key.json','w'))
print(fp)
