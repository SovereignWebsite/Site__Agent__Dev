# Makes a throwaway key pair set standing in for the programme manager's (test only, never published).
import json, hashlib
from cryptography.hazmat.primitives.asymmetric import rsa, ec
from cryptography.hazmat.primitives import serialization as s
def fp(pub): return 'sha256:' + hashlib.sha256(pub.public_bytes(s.Encoding.DER, s.PublicFormat.SubjectPublicKeyInfo)).hexdigest()[:16]
def pem(pub): return pub.public_bytes(s.Encoding.PEM, s.PublicFormat.SubjectPublicKeyInfo).decode()
e = rsa.generate_private_key(public_exponent=65537, key_size=4096); g = ec.generate_private_key(ec.SECP256R1())
for name, k in (('test_enc.pem', e), ('test_sign.pem', g)):
    open(name, 'wb').write(k.private_bytes(s.Encoding.PEM, s.PrivateFormat.PKCS8, s.NoEncryption()))
json.dump({'agent': 'test', 'fingerprint': fp(e.public_key()), 'signing_fingerprint': fp(g.public_key()),
           'bundle': {'encrypt': pem(e.public_key()), 'sign': pem(g.public_key())}}, open('test_key.json', 'w'))
print(fp(e.public_key()), fp(g.public_key()))
