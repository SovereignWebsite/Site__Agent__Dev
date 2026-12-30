# step.sh <commit to stand on> <number of the release> [folder]: see-inside as a release, on whatever is live
set -e
B=$1; N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; W=${3:-$R/rmsi}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
git apply --3way --index $P/source-only.patch 2>/dev/null; ! git grep -n '^<<<<<<<' -- . || exit 1
node scripts/site/release.mjs $N "See what is inside a picture, in your browser" >/dev/null; cp $P/note.md site/versions/$N.md
bash $P/../rm-130/v8/regen.sh; npm run check > /tmp/check-si.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale' /tmp/check-si.txt; }
git add -A; git write-tree
