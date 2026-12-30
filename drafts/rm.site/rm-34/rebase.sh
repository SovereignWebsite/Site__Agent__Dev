# rebase.sh <commit of 1.41.27 on riskmandate.ai> : makes the counting release as 1.41.28 on it, in a new worktree
set -e
R=/home/user/sovereignwebsite; B=$1; W=$R/rmc28; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
git apply --3way --index --exclude=site/versions/1.41.27.md $P/source-only.patch
git diff --name-only --diff-filter=U; ! git grep -n '^<<<<<<<' -- . || exit 1
sed -i "s/SINCE = '1.41.27'/SINCE = '1.41.28'/" scripts/site/count.mjs
node scripts/site/release.mjs 1.41.28 "The site counts how its pages are used, and the privacy page says what, and how to stop it" | head -2
cat $P/note.md > site/versions/1.41.28.md
bash $P/regen.sh; npm run check > /tmp/check28.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale' /tmp/check28.txt | head; }
git add -A; git write-tree
