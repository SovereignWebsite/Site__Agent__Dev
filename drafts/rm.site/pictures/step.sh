# step.sh <commit to stand on> <number of the release> [folder]
set -e
B=$1; N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; W=${3:-$R/n36}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
python3 $P/step.py $W
node scripts/site/release.mjs $N "All our pictures, in one place" >/dev/null; cp $P/note.md site/versions/$N.md
bash $P/../rm-130/v8/regen.sh; npm run check > /tmp/check-pictures.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|Error' /tmp/check-pictures.txt | head; }
git add -A; git write-tree
