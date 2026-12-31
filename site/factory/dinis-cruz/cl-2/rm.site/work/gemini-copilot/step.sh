# step.sh <commit to stand on> <number of the release> <new folder>: the pages for Gemini and Copilot. Local only. Stands on the release with /coding.
set -e
B=$1; N=$2; W=$3; [ -n "$W" ]; R=/home/user/sovereignwebsite; P=$(cd "$(dirname "$0")"; pwd); D=$(cd "$P" && git rev-parse --show-toplevel)
cd $R/riskmandate.ai; grep -qx node_modules .git/info/exclude || { echo "write node_modules in .git/info/exclude first"; exit 1; }
git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
PYTHONDONTWRITEBYTECODE=1 python3 $P/changes.py $W $D/site/factory/dinis-cruz/cl-2/rm.picture/work/just-chat-gemini-copilot
node scripts/site/release.mjs $N "Just a chat, for Gemini and for Copilot" >/dev/null; cp $P/note.md site/versions/$N.md
bash $D/drafts/rm.site/rm-130/v8/regen.sh; npm run check > $W/../check-$N.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|Error|is not|missing' $W/../check-$N.txt | head -20; }
git add -A; git write-tree
