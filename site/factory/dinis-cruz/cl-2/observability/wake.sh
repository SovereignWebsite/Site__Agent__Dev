#!/bin/bash
# One wake in one step, by cl-2.observability@dinis: the counting run, one line in now.md, the checks, one signed commit, push to dev.
# usage, in the root of this repository: bash site/factory/dinis-cruz/cl-2/observability/wake.sh <template clone> <licence clone> <commit trailers file>
# It records only a run that ended well. On STOP it changes nothing and says so. Totals under 5 are never written.
A=site/factory/dinis-cruz/cl-2/observability; L=$(mktemp)
python3 -I $A/run.py "$1" "$2" > "$L" 2>&1; E=$?
cat "$L"; [ $E = 0 ] || { echo "RUN FAILED ($E): nothing recorded"; exit $E; }
git pull -q --rebase --autostash || exit 1
python3 -I - "$L" $A/now.md <<'P'
import re, sys
t = open(sys.argv[1]).read(); p = sys.argv[2]; n = open(p).read()
kept = sum(map(int, re.findall(r': (\d+) row\(s\) kept', t))); bad = sum(int(a) + int(b) for a, b in re.findall(r'(\d+) undecryptable, (\d+) rejected', t))
pend = {}
for s, x in re.findall(r'^obs_drain (\S+) \S+: (\d+) pending', t, re.M): pend.setdefault(s, int(x))   # the count before each drain
box = sum(map(int, re.findall(r'(\d+) from inbox/', t)))   # drained by hand with the report app's button, folded in by this run
rest = sum(pend.values()) + box - kept - bad
start, end = re.search(r'^start (\S+)', t, re.M)[1], re.search(r'^end (\S+)', t, re.M)[1]
line = f"- {start} to {end[11:]}: run of all three sites, {kept if kept >= 5 else 'fewer than 5'} notes kept{f' ({box} of them drained earlier with the button in the report app)' if box else ''}, {bad} unreadable or rejected, {rest} not kept as rows (floods, or steps held for the day's end), {t.count('ALERT')} alerts, reports equal to the rows.\n"
n = re.sub(r'^Updated .*$', f'Updated {end}.', n, count=1, flags=re.M)
i = n.index('- Waiting on: see agent.json.'); open(p, 'w').write(n[:i] + line + n[i:])
P
bash tools/check.sh > /dev/null 2>&1 || { echo "CHECKS FAILED: not committed"; exit 1; }
git add $A && { echo "cl-2.observability: counting run"; echo; cat "$3"; } | git commit -q -F - && git push -q origin dev
git fetch -q origin dev; git status -sb | head -2; git log -1 --format='%h %s'
