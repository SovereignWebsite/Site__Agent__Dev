# test.sh : tries lib.py, cmp.py, txt.py and the guards of push.sh and hand.sh with a made-up page, in a folder of its own. No network, no push.
H="$(cd "$(dirname "$0")" && pwd)"; T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT; bad=0
ok() { if [ "$2" = "$3" ]; then echo "ok: $1"; else echo "NOT OK: $1 (got $2, wanted $3)"; bad=1; fi; }
export RM_WORK="$T/w" RM_SITE="${RM_SITE:-/home/user/risk-mandate/riskmandate.ai}" RM_SESSION=https://example.invalid/session RM_AGENT=test@example
CHECK="${RM_ISSUES:-/home/user/issues__riskmandate}/issues/rm-30/work"; export RM_ISSUES="$T/i"
mkdir -p "$T/w/p" "$T/i/issues/rm-30" && cp -r "$CHECK" "$T/i/issues/rm-30/" && cd "$T/w/p" &&
printf '<!doctype html><html><script>no()</script><p>It can read <b>every page</b> that you open.</p></html>' > A1.html && python3 "$H/txt.py" A1 >/dev/null &&
echo "A1 | 2026-12-31T13:00:00Z | 200 https://example.invalid/a | $(stat -c %s A1.html) | $(sha256sum A1.html | cut -d' ' -f1) | https://example.invalid/a" > log.txt
read_it() { python3 - "$H" "$1" <<'P'
import sys;sys.path.insert(0,sys.argv[1])
from lib import *
d=json.load(open(I+'rm-30/work/kind-9__claude-gmail-connector.json'));d['shape']=d['shape'];d.pop('missing',None)
finish(999,'p','github-actions',f'# A made-up reading\n\nThe page says "{sys.argv[2]}" [A1].\n',{'A1':'A made-up page'},'Nobody',d,read_note='made up',started=Z)
P
}
read_it 'every page that you open' >/dev/null; ok 'a quotation that is there' $? 0
D="$T/i/issues/rm-999/work"; node "$T/i/issues/rm-30/work/check-abp.mjs" "$D/picture-data.json" >/dev/null; ok 'the data has the form of kind 9' $? 0
grep -q "$(date -u +%Y-%m-%d)" "$D/picture-data.json" && grep -q test@example "$D/second-reading.provenance.json"; ok 'the day and the name are of today and of the agent' $? 0
compare_it() { python3 - "$H" "$1" <<'P'
import sys;sys.path.insert(0,sys.argv[1])
from cmp import *
compare(999,'p',f'# Compared\n\nIt says "{sys.argv[2]}".\n',lambda d:None,[],'made up','','Nobody')
P
}
compare_it 'every page that you open' >/dev/null; ok 'a comparison with a true quotation' $? 0
compare_it 'no page at all' >/dev/null; ok 'a comparison with a wrong quotation is refused' $? 1
read_it 'every page that you close' >/dev/null; ok 'a wrong quotation is refused' $? 1
git init -q -b other "$T/i" && for s in push hand; do bash "$H/$s.sh" 999 1 x >/dev/null 2>&1; ok "$s.sh stops on another branch" $? 1; done
git -C "$T/i" log -1 >/dev/null 2>&1; ok 'nothing was committed' $? 128
exit $bad
