# Reader's rules test for pm-side/lane_tool.py read (cl-8.security re-check 2bb49c2, conditions 8 and 9).
#   python3 -I reader_test.py   (in a folder holding lane_tool.py, test_key.json and test_enc.pem from make_test_key.py)
import base64, datetime, json, os, subprocess, sys
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import serialization as s
from sgit_ai.crypto.PKI__Crypto import PKI__Crypto
pk = PKI__Crypto(); K = json.load(open('test_key.json')); ME = K['fingerprint']
pm = s.load_pem_public_key(K['bundle']['encrypt'].encode())
dev = ec.generate_private_key(ec.SECP256R1()); dfp = pk.compute_fingerprint(dev.public_key())
dspki = base64.b64encode(dev.public_key().public_bytes(s.Encoding.DER, s.PublicFormat.SubjectPublicKeyInfo)).decode()
now = datetime.datetime.now(datetime.timezone.utc); n = [0]
def iso(dt): return dt.isoformat().replace('+00:00', 'Z')
def seal(obj): return pk.hybrid_encrypt(pm, obj if isinstance(obj, (str, bytes)) else json.dumps(obj), dev, dfp)
def msg(**kw):
    n[0] += 1; m = dict(id=f'id{n[0]}', to=ME, at=iso(now), device=dfp, type='comment', item='x', text='t'); m.update(kw); return m
def enrol(secret='S1', **kw):
    proof = base64.b64encode(pk.sign(dev, f'enrol:{secret}:{dfp}'.encode())).decode()
    return msg(type='enrol', enrol_secret=secret, enrol_proof=proof, device_keys=dict(sign_fp=dfp, sign_spki=dspki), **kw)
def run(lines, confirm=False):
    if confirm:
        st = json.load(open('rt.json')); st['confirmed'].append(dfp); json.dump(st, open('rt.json', 'w'))
    r = subprocess.run([sys.executable, '-I', 'lane_tool.py', 'read', '--enc-key', 'test_enc.pem', '--state', 'rt.json',
                        '--enrol-secret', 'S1', '--me', ME], input='\n'.join(lines) + '\n', capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return [json.loads(l) for l in r.stdout.splitlines()]
if os.path.exists('rt.json'): os.remove('rt.json')
replay = seal(msg(text='first'))
cases = [  # (name, line, expected result, expected reason substring)
    ('good enrol', seal(enrol()), 'act', None),
    ('second enrol quoting a used secret', seal(enrol()), 'material only', 'already used'),
    ('unconfirmed device', seal(msg()), 'material only', 'not confirmed'),
    ('garbage line (not base64 JSON)', 'not-a-payload!!', 'material only', 'refused'),
    ('plaintext not an object', seal('[1,2,3]'), 'material only', 'not an object'),
    ('enrol with no device_keys', seal(msg(type='enrol', enrol_secret='S1', enrol_proof='AA==')), 'material only', 'refused: KeyError'),
    ('non-ISO at', seal(msg(at='yesterday')), 'material only', 'refused: ValueError'),
]
res = run([c[1] for c in cases])
cases2 = [
    ('confirmed device, good message', replay, 'act', None),
    ('replayed id', replay, 'material only', 'replayed id'),
    ('wrong to', seal(msg(to='sha256:ffffffffffffffff')), 'material only', 'wrong to'),
    ('stale at', seal(msg(at=iso(now - datetime.timedelta(hours=25)))), 'material only', 'stale at'),
    ('future at', seal(msg(at=iso(now + datetime.timedelta(minutes=10)))), 'material only', 'future at'),
    ('naive at', seal(msg(at=now.replace(tzinfo=None).isoformat())), 'material only', 'naive at'),
    ('good message after all the bad ones', seal(msg(text='last')), 'act', None),
]
res += run([c[1] for c in cases2], confirm=True)
res += run([replay])   # a fresh run: seen ids were saved to state.json, so the replay is still refused
cases3 = [('replay in a later run', None, 'material only', 'replayed id')]
ok = True
for (name, _, want, why), r in zip(cases + cases2 + cases3, res):
    good = r['result'] == want and (why is None or any(why in w for w in r['why']))
    ok &= good; print('pass' if good else 'FAIL', '|', name, '|', r['result'], r['why'])
print('ALL PASS' if ok and len(res) == len(cases + cases2 + cases3) else 'SOME FAILED'); sys.exit(0 if ok else 1)
