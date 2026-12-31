#!/usr/bin/env python3
"""Rebuild one day's report from the rows and compare it with the report that was published. Reads only: it touches no
lane, no server and no vault, and writes nothing. For the first round between the two counting agents (first-round.md).

    python3 -I compare_day.py <template clone> <site> <day> [--work ~/.sg-send/obs/work]

Pull both vaults of the site first. Prints totals and one hash, never a row, a visitor code or a key.
Exit 0: equal. Exit 1: different. Exit 2: a file is missing.
"""
import argparse, hashlib, json, os, sys

sys.dont_write_bytecode = True
ap = argparse.ArgumentParser()
ap.add_argument('template'); ap.add_argument('site'); ap.add_argument('day')
ap.add_argument('--work', default=os.path.expanduser('~/.sg-send/obs/work'))
o = ap.parse_args()
sys.path.insert(0, os.path.join(os.path.abspath(o.template), 'tools'))
import obs_lib  # noqa: E402

data, rep = (os.path.join(o.work, o.site, d) for d in ('data', 'reports'))
ev, dr = os.path.join(data, 'events'), os.path.join(data, 'drops')
published = os.path.join(rep, 'days', f'{o.day}.json')
for p in (ev, published):
    if not os.path.exists(p): print('missing:', os.path.basename(p)); sys.exit(2)


def rows(day):
    p = os.path.join(ev, f'{day}.jsonl')
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def load(p): return json.load(open(p)) if os.path.exists(p) else None


pub = json.load(open(os.path.join(o.template, 'sites', o.site, 'site.json')))
earlier = {r['vid'] for f in os.listdir(ev) if f.endswith('.jsonl') and f[:10] < o.day for r in rows(f[:10]) if r.get('vid')}
day = rows(o.day)
built = json.loads(obs_lib.dumps(obs_lib.aggregate(day, o.day, o.site, earlier, int(pub.get('country_min') or 0),
                                                 load(os.path.join(dr, f'{o.day}.json')), load(os.path.join(ev, f'{o.day}.alone.json')))))
theirs = load(published)
h = lambda d: hashlib.sha256(json.dumps(d, sort_keys=True).encode()).hexdigest()[:16]
print(f'{o.site} {o.day}: {len(day)} rows in the vault')
for k in ('views', 'reads', 'page_loads'): print(f'  {k}: rebuilt {built["totals"].get(k)}, published {theirs["totals"].get(k)}')
print(f'  whole report: rebuilt {h(built)}, published {h(theirs)}')
same = built == theirs
print('EQUAL' if same else 'DIFFERENT in: ' + ', '.join(sorted(k for k in {*built, *theirs} if built.get(k) != theirs.get(k))))
sys.exit(0 if same else 1)
