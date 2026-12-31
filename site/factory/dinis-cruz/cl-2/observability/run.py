#!/usr/bin/env python3
"""One counting run for the three sites in one command, by cl-2.observability@dinis.

usage: python3 -I run.py <template clone> <licence clone> [--dry]

It stops before any drain when one of these does not stand: the licence ledger at dev head says "issued" with no halt, the
template clone is at the read commit with no local change, and a write address answers an empty post with 400 and no
redirect. Then, site by site: the drain once, compare_day.py for today and yesterday (UTC), and the pending count after it.
It stops at the first site that fails. --dry does the checks and counts only. It prints counts and hashes, never a row or a key.
"""
import datetime, json, os, re, subprocess, sys, urllib.error, urllib.request

READ_COMMIT = 'e87e8f1'                                 # the template version that was read; change it only after a new reading
SITES = ['send.sgit.ai', 'newsroom.sgit.ai', 'riskmandate.ai']
HOST = 'https://dev.send.sgraph.ai'
AGENT = 'cl-2.observability@dinis'
LEDGER = 'site/factory/dinis-cruz/cl-2/licence-to-operate/ledger.json'
HERE = os.path.dirname(os.path.abspath(__file__))


def stop(why): print('STOP: ' + why); sys.exit(2)


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def git(cwd, *a):
    code, out, _ = run(['git', *a], cwd)
    if code: stop(f'git {a[0]} failed in {os.path.basename(cwd)}')
    return out.strip()


def find(o):
    if isinstance(o, dict):
        if o.get('agent') == AGENT: return o
        o = list(o.values())
    for x in o if isinstance(o, list) else []:
        r = find(x)
        if r: return r


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): return None


def empty_post(host, vid):
    req = urllib.request.Request(f'{host}/api/vault/append/write/{vid}', data=b'{}', headers={'content-type': 'application/json'})
    try: return urllib.request.build_opener(NoRedirect).open(req, timeout=30).status
    except urllib.error.HTTPError as e: return e.code
    except Exception as e: return type(e).__name__


def say(text):
    for line in text.splitlines():
        if re.match(r'obs_drain|  |EQUAL|DIFFERENT|\S+ \d{4}-', line): print(line[:400])


def main():
    args = [a for a in sys.argv[1:] if a != '--dry']; dry = '--dry' in sys.argv
    if len(args) != 2: sys.exit(__doc__)
    tpl, lic = map(os.path.abspath, args)
    now = datetime.datetime.now(datetime.timezone.utc)
    print('start ' + now.strftime('%Y-%m-%dT%H:%MZ'))
    git(lic, 'fetch', '-q', '--depth', '1', 'origin', 'dev')
    ledger = json.loads(git(lic, 'show', 'FETCH_HEAD:' + LEDGER)); mine = find(ledger) or {}
    if ledger.get('halt') is not None or mine.get('state') != 'issued': stop('the licence ledger says halt or not issued')
    if not git(tpl, 'rev-parse', 'HEAD').startswith(READ_COMMIT) or git(tpl, 'status', '--porcelain'): stop('the template clone is not the version that was read')
    git(tpl, 'fetch', '-q', '--depth', '1', 'origin', 'dev')
    if not git(tpl, 'rev-parse', 'FETCH_HEAD').startswith(READ_COMMIT): print('NOTE: the template has a newer version at dev; read it. This run uses ' + READ_COMMIT)
    for s in SITES:
        pub = json.load(open(os.path.join(tpl, 'sites', s, 'site.json')))
        code = empty_post(HOST, pub['vault_id'])
        if code != 400: stop(f'{s}: the empty post answered {code}, not 400')
    print('checks: licence issued, no halt; template ' + READ_COMMIT + '; empty posts 400')
    days = [(now - datetime.timedelta(days=1)).strftime('%Y-%m-%d'), now.strftime('%Y-%m-%d')]
    for s in SITES:
        drain = [sys.executable, '-I', 'tools/obs_drain.py', 'sites/' + s]
        code, out, _ = run(drain + (['--dry'] if dry else []), tpl); say(out)
        if code: stop(f'{s}: the drain ended with {code}; look at it by hand')
        if dry: continue
        for d in days:
            code, out, _ = run([sys.executable, '-I', os.path.join(HERE, 'compare_day.py'), tpl, s, d], tpl); say(out)
            if code: stop(f'{s} {d}: the report does not equal the rows, or could not be compared')
        code, out, _ = run(drain + ['--dry'], tpl); say(out)
    print('end ' + datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'))


main()
