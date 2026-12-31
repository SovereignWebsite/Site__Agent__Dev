# push.sh N PR TITLE : commit and push my reading of rm-N, and only then show the first reading in pull request PR
set -e; S=/tmp/claude-0/s/682397336441/scratchpad; R=repos/SovereignWebsite/Issues__RiskMandate; cd /home/user/issues__riskmandate
[ "$(git branch --show-current)" = "cl-1/rm-$1" ]
sed "1s/.*/rm-$1: a second reading of $3, before the first was opened/" $S/msg9 > $S/m; git add issues/rm-$1/work; git commit -q -F $S/m; git push -q -u origin cl-1/rm-$1 2>&1 | grep -E 'error|rejected' || true
[ "$(git rev-parse HEAD)" = "$(git ls-remote origin refs/heads/cl-1/rm-$1 | cut -f1)" ]; git log -1 --format='PUSHED %h %cI'
gh api $R/pulls/$2 --jq '[.title,.state,.head.ref]|@tsv'; git fetch -q origin $(gh api $R/pulls/$2 --jq .head.ref); git rev-parse --short FETCH_HEAD
for f in $(git ls-tree -r --name-only FETCH_HEAD issues/rm-$1/work | grep md$); do echo "=== $f"; git show FETCH_HEAD:$f; done
echo ==== COMMENTS; gh api $R/issues/$1/comments --jq '.[]|"\(.created_at) \(.body[:500])"'
