# step.sh <commit to stand on> <number of the release> [folder to build in]: "Just a chat" from version 7 to version 8, on whatever is live
set -e
B=$1; N=$2; [ -n "$N" ]; R=/home/user/sovereignwebsite; W=${3:-$R/rmv8}; P=$(cd "$(dirname "$0")"; pwd); cd $R/riskmandate.ai; git fetch -q origin; git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
node scripts/site/release.mjs $N "Just a chat, version 8: once is one question and one result" >/dev/null
cp $P/note.md site/versions/$N.md
python3 -I $P/step.py $W $P/../../../rm.evidence/pictures/just-chat
bash $P/regen.sh; npm run check > /tmp/check-v8.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|fail' /tmp/check-v8.txt | head; }
git add -A; git write-tree
