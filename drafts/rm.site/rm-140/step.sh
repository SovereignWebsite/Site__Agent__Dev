# step.sh <commit to stand on> <number of the release> [folder]
set -e
B=$1; N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; W=${3:-$R/n33}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; [ -d $W ] || git worktree add -q --detach $W $B; cd $W; [ -e node_modules ] || ln -s ../rmw/node_modules node_modules
python3 $P/changes.py $W
node scripts/site/release.mjs $N "Sentences that were not true any more" >/dev/null; cp $P/note.md site/versions/$N.md
bash $P/../rm-130/v8/regen.sh; node scripts/packs/build-abp-people-pack.mjs >/dev/null; npm run check > /tmp/check-140.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|is not' /tmp/check-140.txt | head -20; }
git add -A; git write-tree
