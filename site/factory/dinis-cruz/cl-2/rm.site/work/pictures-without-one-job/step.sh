# step.sh <commit to stand on> <number of the release> <new folder>: "All our pictures" without One job. Local only. Needs the clone and rmw as restart.md says.
# It runs step.py of cl-1.rm.site (drafts/rm.site/pictures) with LEAVE_OUT, and puts in the note and the preview for links that do not show One job.
set -e
B=$1; N=$2; W=$3; [ -n "$W" ]; R=/home/user/sovereignwebsite; P=$(cd "$(dirname "$0")"; pwd); D=$(cd "$P" && git rev-parse --show-toplevel)/drafts/rm.site
cd $R/riskmandate.ai; grep -qx node_modules .git/info/exclude || { echo "write node_modules in .git/info/exclude first"; exit 1; }
git worktree add -q --detach $W $B; cd $W; ln -s ../rmw/node_modules node_modules
LEAVE_OUT="one-job" PYTHONDONTWRITEBYTECODE=1 python3 $D/pictures/step.py $W; cp $P/pictures-share.jpg site/assets/pictures/
node scripts/site/release.mjs $N "All our pictures, in one place" >/dev/null; cp $P/note.md site/versions/$N.md
bash $D/rm-130/v8/regen.sh; npm run check > $W/../check-$N.txt 2>&1 && echo "check green" || { echo RED; grep -E '^not ok|stale|Error|is not' $W/../check-$N.txt | head -20; }
git add -A; git write-tree
