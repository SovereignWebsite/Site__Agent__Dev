# Opens what the browser test captured (posts.json) with sgit's own code and verifies every signature.
#   python3 -I open_with_sgit.py   (in the folder holding test_priv.pem and posts.json from the test run)
import json, base64
from sgit_ai.crypto.PKI__Crypto import PKI__Crypto
from cryptography.hazmat.primitives import serialization as s
pk = PKI__Crypto(); priv = s.load_pem_private_key(open('test_priv.pem', 'rb').read(), None); dev = None
for p in json.load(open('posts.json')):
    b = p['body']; env = json.loads(base64.b64decode(b['payload'])); r = pk.hybrid_decrypt(priv, b['payload']); m = json.loads(r['plaintext'])
    if m['type'] == 'enrol':
        dev = s.load_der_public_key(base64.b64decode(m['device']['sign_spki']))
        assert pk.compute_fingerprint(dev) == m['device']['sign_fp'] == env['f']
        pk.verify(dev, base64.b64decode(m['enrol_proof']), ('enrol:' + m['enrol_secret'] + ':' + m['device']['sign_fp']).encode())
    pk.verify(dev, base64.b64decode(env['s']), base64.b64decode(env['c']))
    print('opened and verified:', m['type'], m.get('item'))
