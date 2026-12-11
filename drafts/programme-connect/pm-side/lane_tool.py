# The programme manager's side of the lane, for cl-8.programme-manager to run in its own session. DRAFT.
# Uses sgit's own crypto (pip sgit-ai). Private keys are read from PEM files the caller names; this script never
# prints, copies or stores them.
#
#   connect   make the connect code (QR 1) fragment:   lane_tool.py connect --lane ID --token TOK --key-file site/keys/cl-8.programme-manager.json [--minutes 10]
#             prints the URL fragment and the one-time enrolment secret to remember for the check.
#   receipt   after Dinis confirms the device fingerprint in the session (QR 2):
#             lane_tool.py receipt --lane ID --device sha256:... --sign-key signing_private.pem [--pass-file F]
#   read      open messages and apply the reader's rules: lane_tool.py read --enc-key encryption_private.pem
#             [--pass-file F] --state state.json --enrol-secret S --me sha256:<my enc fp> < payloads.txt (one per line)
#
# Reader's rules (cl-8.security, review 469192a, condition 5), all must hold or the message is material only:
#   1 it opens with my key, its 'to' is my encryption-key fingerprint;
#   2 its signature verifies with a device key from an enrol message whose secret matched and whose device
#     fingerprint Dinis confirmed in my session (state.json 'confirmed');
#   3 its 'id' was never seen before (state.json 'seen');
#   4 its 'at' is no more than 24 hours old and no more than 5 minutes in the future.
import argparse, base64, datetime, json, secrets, sys, time
from cryptography.hazmat.primitives import serialization as s
from sgit_ai.crypto.PKI__Crypto import PKI__Crypto

pk = PKI__Crypto()
URL = 'https://sovereignwebsite.github.io/Site__Agent__Programme-Manager/factory/dinis-cruz/cl-8/programme/connect/'


def priv(path, pass_file):
    pw = open(pass_file, 'rb').read().strip() if pass_file else None
    return s.load_pem_private_key(open(path, 'rb').read(), password=pw)


def connect(a):
    k = json.load(open(a.key_file))
    exp = int(time.time()) + 60 * a.minutes
    secret = secrets.token_urlsafe(24)
    frag = f"v=1&lane={a.lane}&tok={a.token}&enrol={secret}&exp={exp}&pm={k['fingerprint']}&pms={k['signing_fingerprint']}"
    print(json.dumps({'url': URL + '#' + frag, 'enrol_secret': secret, 'expires': exp}, indent=1))


def receipt(a):
    sig = pk.sign(priv(a.sign_key, a.pass_file), f'receipt:v1:{a.lane}:{a.device}'.encode())
    print(URL + '#v=1&receipt=' + base64.b64encode(sig).decode().replace('+', '%2B').replace('/', '%2F').replace('=', '%3D'))


def read(a):
    key = priv(a.enc_key, a.pass_file)
    try: st = json.load(open(a.state))
    except FileNotFoundError: st = {'devices': {}, 'confirmed': [], 'seen': []}
    now = datetime.datetime.now(datetime.timezone.utc)
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        why = []
        try:
            env = json.loads(base64.b64decode(line)); m = json.loads(pk.hybrid_decrypt(key, line)['plaintext'])
        except Exception as e:
            print(json.dumps({'result': 'unreadable', 'why': type(e).__name__})); continue
        if m.get('to') != a.me: why.append('wrong to')
        if m.get('id') in st['seen']: why.append('replayed id')
        at = datetime.datetime.fromisoformat(str(m.get('at', '1970-01-01T00:00:00+00:00')).replace('Z', '+00:00'))
        if now - at > datetime.timedelta(hours=24) or at - now > datetime.timedelta(minutes=5): why.append('stale at')
        if m.get('type') == 'enrol':
            dk = m.get('device_keys', {}); dev = s.load_der_public_key(base64.b64decode(dk['sign_spki']))
            if pk.compute_fingerprint(dev) != dk['sign_fp'] or dk['sign_fp'] != env.get('f'): why.append('device key mismatch')
            if m.get('enrol_secret') != a.enrol_secret: why.append('wrong enrolment secret')
            try: pk.verify(dev, base64.b64decode(m['enrol_proof']), f"enrol:{m['enrol_secret']}:{dk['sign_fp']}".encode())
            except Exception: why.append('bad enrolment proof')
            signer = dev
            if not why: st['devices'][dk['sign_fp']] = dk['sign_spki']
        else:
            spki = st['devices'].get(env.get('f'))
            signer = s.load_der_public_key(base64.b64decode(spki)) if spki else None
            if not signer: why.append('unknown device')
            elif env.get('f') not in st['confirmed']: why.append('device not confirmed by Dinis')
        if signer:
            try: pk.verify(signer, base64.b64decode(env['s']), base64.b64decode(env['c']))
            except Exception: why.append('bad signature')
        if m.get('id'): st['seen'].append(m['id'])
        print(json.dumps({'result': 'act' if not why else 'material only', 'why': why, 'type': m.get('type'),
                          'item': m.get('item'), 'text': m.get('text'), 'device': env.get('f'), 'at': m.get('at')}))
    json.dump(st, open(a.state, 'w'), indent=1)


p = argparse.ArgumentParser(); sub = p.add_subparsers(dest='cmd', required=True)
c = sub.add_parser('connect'); c.add_argument('--lane', required=True); c.add_argument('--token', required=True)
c.add_argument('--key-file', required=True); c.add_argument('--minutes', type=int, default=10)
r = sub.add_parser('receipt'); r.add_argument('--lane', required=True); r.add_argument('--device', required=True)
r.add_argument('--sign-key', required=True); r.add_argument('--pass-file')
d = sub.add_parser('read'); d.add_argument('--enc-key', required=True); d.add_argument('--pass-file'); d.add_argument('--state', required=True)
d.add_argument('--enrol-secret', required=True); d.add_argument('--me', required=True)
a = p.parse_args(); {'connect': connect, 'receipt': receipt, 'read': read}[a.cmd](a)
