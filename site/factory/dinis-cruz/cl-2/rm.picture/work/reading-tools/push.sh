# push.sh N PR TITLE : commit and push my reading of rm-N, and only then show the first reading in pull request PR
. "$(dirname "$0")/env.sh" && B="$RM_BRANCH/rm-$1" && cd "$RM_ISSUES" && [ "$(git branch --show-current)" = "$B" ] &&
git add "issues/rm-$1/work" && rm_commit "rm-$1: a second reading of $3, before the first was opened" &&
git push -q -u origin "$B" && rm_pushed "$B" && git log -1 --format='PUSHED %h %cI' &&
gh api "$RM_REPO/pulls/$2" --jq '[.title,.state,.head.ref]|@tsv' && git fetch -q origin "$(gh api "$RM_REPO/pulls/$2" --jq .head.ref)" && git rev-parse --short FETCH_HEAD &&
for f in $(git ls-tree -r --name-only FETCH_HEAD "issues/rm-$1/work" | grep 'md$'); do echo "=== $f"; git show "FETCH_HEAD:$f"; done &&
echo ==== COMMENTS && gh api "$RM_REPO/issues/$1/comments?per_page=100" --jq '.[]|"\(.created_at) \(.body[:500])"'
